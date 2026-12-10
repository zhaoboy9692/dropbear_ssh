#!/usr/bin/env python3
"""
腾讯 JCE (Jce Compact Encoding) 协议解码器
用于解析 sk.acc.qq.com 的请求/响应数据
"""

import sys
import gzip
import io
import struct
import json


class JceDecoder:
    """JCE 二进制协议解码器"""

    # JCE 数据类型
    TYPE_INT8 = 0
    TYPE_INT16 = 1
    TYPE_INT32 = 2
    TYPE_INT64 = 3
    TYPE_FLOAT = 4
    TYPE_DOUBLE = 5
    TYPE_STRING1 = 6  # 长度 1 字节
    TYPE_STRING4 = 7  # 长度 4 字节
    TYPE_MAP = 8
    TYPE_LIST = 9
    TYPE_STRUCT_BEGIN = 10
    TYPE_STRUCT_END = 11
    TYPE_ZERO = 12  # 值为0的数字
    TYPE_BYTES = 13  # SimpleList (byte[])

    TYPE_NAMES = {
        0: "int8", 1: "int16", 2: "int32", 3: "int64",
        4: "float", 5: "double", 6: "string1", 7: "string4",
        8: "map", 9: "list", 10: "struct_begin", 11: "struct_end",
        12: "zero", 13: "bytes"
    }

    def __init__(self, data: bytes):
        self.data = data
        self.pos = 0
        self.depth = 0

    def _read_byte(self):
        b = self.data[self.pos]
        self.pos += 1
        return b

    def _read_bytes(self, n):
        bs = self.data[self.pos:self.pos + n]
        self.pos += n
        return bs

    def _read_head(self):
        """读取 JCE tag 头: 返回 (type, tag)"""
        b = self._read_byte()
        typ = b & 0x0F
        tag = (b & 0xF0) >> 4
        if tag == 15:  # 扩展 tag
            tag = self._read_byte()
        return typ, tag

    def _read_int8(self):
        return struct.unpack('!b', self._read_bytes(1))[0]

    def _read_int16(self):
        return struct.unpack('!h', self._read_bytes(2))[0]

    def _read_int32(self):
        return struct.unpack('!i', self._read_bytes(4))[0]

    def _read_int64(self):
        return struct.unpack('!q', self._read_bytes(8))[0]

    def _read_float(self):
        return struct.unpack('!f', self._read_bytes(4))[0]

    def _read_double(self):
        return struct.unpack('!d', self._read_bytes(8))[0]

    def read_value(self, typ):
        """根据类型读取值"""
        if typ == self.TYPE_INT8:
            return self._read_int8()
        elif typ == self.TYPE_INT16:
            return self._read_int16()
        elif typ == self.TYPE_INT32:
            return self._read_int32()
        elif typ == self.TYPE_INT64:
            return self._read_int64()
        elif typ == self.TYPE_FLOAT:
            return self._read_float()
        elif typ == self.TYPE_DOUBLE:
            return self._read_double()
        elif typ == self.TYPE_STRING1:
            length = self._read_byte()
            return self._read_bytes(length).decode('utf-8', errors='replace')
        elif typ == self.TYPE_STRING4:
            length = self._read_int32()
            return self._read_bytes(length).decode('utf-8', errors='replace')
        elif typ == self.TYPE_MAP:
            count_typ, _ = self._read_head()
            count = self.read_value(count_typ)
            result = {}
            for _ in range(count):
                kt, _ = self._read_head()
                key = self.read_value(kt)
                vt, _ = self._read_head()
                val = self.read_value(vt)
                result[str(key)] = val
            return result
        elif typ == self.TYPE_LIST:
            count_typ, _ = self._read_head()
            count = self.read_value(count_typ)
            result = []
            for _ in range(count):
                et, _ = self._read_head()
                result.append(self.read_value(et))
            return result
        elif typ == self.TYPE_STRUCT_BEGIN:
            self.depth += 1
            result = {}
            while self.pos < len(self.data):
                t, tag = self._read_head()
                if t == self.TYPE_STRUCT_END:
                    self.depth -= 1
                    break
                val = self.read_value(t)
                result[f"tag_{tag}"] = val
            return result
        elif typ == self.TYPE_STRUCT_END:
            return None
        elif typ == self.TYPE_ZERO:
            return 0
        elif typ == self.TYPE_BYTES:
            # SimpleList: head + length + raw bytes
            head_typ, _ = self._read_head()  # 内部类型标记 (通常是 0 = byte)
            length_typ, _ = self._read_head()
            length = self.read_value(length_typ)
            raw = self._read_bytes(length)
            # 尝试 GZIP 解压
            if len(raw) > 2 and raw[0:2] == b'\x1f\x8b':
                try:
                    decompressed = gzip.decompress(raw)
                    # 尝试递归解析 JCE
                    try:
                        sub = JceDecoder(decompressed)
                        parsed = sub.decode_all()
                        return {"_gzip_jce": parsed, "_raw_len": len(raw), "_decompressed_len": len(decompressed)}
                    except:
                        # 尝试 UTF-8
                        try:
                            return {"_gzip_text": decompressed.decode('utf-8', errors='replace'), "_raw_len": len(raw)}
                        except:
                            return {"_gzip_hex": decompressed.hex(), "_raw_len": len(raw)}
                except:
                    pass
            return {"_bytes_hex": raw[:200].hex() + ("..." if len(raw) > 200 else ""), "_len": len(raw)}
        else:
            return f"<unknown_type_{typ}>"

    def decode_all(self):
        """解码整个 JCE 流"""
        result = {}
        while self.pos < len(self.data):
            try:
                typ, tag = self._read_head()
                if typ == self.TYPE_STRUCT_END:
                    break
                val = self.read_value(typ)
                key = f"tag_{tag}"
                if key in result:
                    # 处理同名 tag
                    if isinstance(result[key], list):
                        result[key].append(val)
                    else:
                        result[key] = [result[key], val]
                else:
                    result[key] = val
            except (IndexError, struct.error) as e:
                result["_parse_error"] = f"在偏移 {self.pos} 处解析错误: {e}"
                result["_remaining_hex"] = self.data[self.pos:self.pos + 100].hex()
                break
        return result


def decode_hex(hex_str: str) -> dict:
    """解码 hex 格式的 JCE 数据"""
    data = bytes.fromhex(hex_str.replace(" ", "").replace("\n", ""))
    decoder = JceDecoder(data)
    return decoder.decode_all()


def main():
    if len(sys.argv) < 2:
        print("用法:")
        print("  python3 jce_decode.py <hex_data>")
        print("  python3 jce_decode.py -f <binary_file>")
        print()
        print("示例:")
        print('  python3 jce_decode.py "13000001aa0001ff..."')
        return

    if sys.argv[1] == "-f":
        with open(sys.argv[2], "rb") as f:
            data = f.read()
    else:
        hex_str = "".join(sys.argv[1:])
        data = bytes.fromhex(hex_str.replace(" ", "").replace("\n", ""))

    decoder = JceDecoder(data)
    result = decoder.decode_all()
    print(json.dumps(result, indent=2, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
