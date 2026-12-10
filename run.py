import requests
import frida
cookies = {
    '_ga': 'GA1.1.6ccdca04-9e9a-4114-8295-a9e1c45cf0aa',
    'kndctr_8AD56F28618A50850A495FB6_AdobeOrg_identity': 'CiYxNDU3MzAxMzU4MDY2MzUzMDI2NDU2OTEzMDgxMDcyOTAxMTA4NFIOCICgz6a2MyoDVkE2MALwAYCgz6a2Mw==',
    '__stripe_mid': 'b5046fb7-45c1-478d-b43a-10b9367b28e399d0a6',
    'edgesessions_enabled': 'rollout',
    'cf-locale': 'zh-CN',
    'cfz_facebook-pixel': '%7B%22dzQR_fb-pixel%22%3A%7B%22v%22%3A%22fb.2.1766923202880.1308224307%22%2C%22e%22%3A1798459202880%7D%7D',
    'cfz_adobe': '%7B%22MsVJ_ecid%22%3A%7B%22v%22%3A%22CiYxNDU3MzAxMzU4MDY2MzUzMDI2NDU2OTEzMDgxMDcyOTAxMTA4NFIOCICgz6a2MyoDVkE2MALwAYCgz6a2Mw%22%2C%22e%22%3A1802232572968%7D%7D',
    'cfz_google-analytics_v4': '%7B%22nzcr_ga4%22%3A%7B%22v%22%3A%226ccdca04-9e9a-4114-8295-a9e1c45cf0aa%22%2C%22e%22%3A1799554830728%7D%2C%22nzcr_engagementDuration%22%3A%7B%22v%22%3A%221272%22%2C%22e%22%3A1799554832485%7D%2C%22nzcr_engagementStart%22%3A%7B%22v%22%3A%221768018832485%22%2C%22e%22%3A1799554832485%7D%2C%22nzcr_counter%22%3A%7B%22v%22%3A%2222%22%2C%22e%22%3A1799554830728%7D%2C%22nzcr_session_counter%22%3A%7B%22v%22%3A%222%22%2C%22e%22%3A1799554830728%7D%2C%22nzcr__z_ga_audiences%22%3A%7B%22v%22%3A%226ccdca04-9e9a-4114-8295-a9e1c45cf0aa%22%2C%22e%22%3A1798459202880%7D%2C%22nzcr_let%22%3A%7B%22v%22%3A%221768018830728%22%2C%22e%22%3A1799554830728%7D%7D',
    'dark-mode': 'off',
    'vses2': 'cfes-bce1bb99e0-33934be56cda1cdc526b08bded92f400040446c4f2189bf2359fe3def65f59f3-b99jm84uhmaep5jocbqepineofkqskee',
    '__cf_logged_in': '1',
    'CF_VERIFIED_DEVICE_952cb8d7966d4709760ae79a3c76517f9ea072176a3639e1d1a40d2b14c375fe': '1774507505',
    'curr-account': '{"bce1bb99e0f7f42d20dae871cbcc0d5f":"d181d0d26bda3fe24a2042f307909e87"}',
    'cf_v': '391f737a',
    '__cflb': '04dToPgQ72PpGczG6eKR7zp4KPokgBmcVrXAz8Atnq',
    '__stripe_sid': 'b4c4fe5f-51ad-416d-9072-11c505e3967bec6af3',
    'cf_clearance': 'vCOXusXcHeVAodK0mRkpMGMEdjfG3zkvzDcqJI673SI-1774749396-1.2.1.1-sY3iJhcIhxokLp1T20Itr8GP21xD3QpeTsZCbnFDLzQjxeN8fprRpK1VAHlOCmOPbQFt3K_Lfa17eSpwVdH11.6I.vnWz.iEN62dou5Nzva1NayXVtqbM_FrzGHKDjDDfrHWDCXsvnAHrFk.GkQoXYlN6y8xbyJyP84GoLQZCeEmgeQ6CxEGmjawpC6yOd00lPdwORuLzKcx3ludjdy9eGiuSljzjmFSyijqu.0g9bE',
    'OptanonConsent': 'isGpcEnabled=0&datestamp=Sun+Mar+29+2026+09%3A56%3A37+GMT%2B0800+(%E4%B8%AD%E5%9B%BD%E6%A0%87%E5%87%86%E6%97%B6%E9%97%B4)&version=202510.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=NotLandingPage&groups=C0001%3A1%2CC0003%3A0%2CC0002%3A0%2CC0004%3A0&AwaitingReconsent=false&consentId=89098b79-9bae-49e7-98b4-22fbd7be4200&interactionCount=0&isAnonUser=1',
    '__cf_bm': '5W8e_SQDcEkV_tHFQMtY5NbWB7DaVMM_HI5NlNJmr2k-1774749507.2961888-1.0.1.1-XwdFqJ5l1xW_Dwt1EOhJ3qdYa1eCg6W8BF1AfnxkwYQR3YjM0LIs4DuCWwgSYl.nXLu.ZSEG0P4KJoSoHZWc8Ovi16JwCaBA_ac9s7ytzuAJhebdsWsk121alRYApyw4',
    '_cfuvid': 'RMP6FKm41rYU2Ucb3rNGogTDHe_YLB57U2PpwDDmjvA-1774749507.2961888-1.0.1.1-jMdrLeyBWvESHhx8qMWCrQhfZIg3EWoncAYCfoHagLo',
}

headers = {
    'accept': '*/*',
    'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'cache-control': 'no-cache',
    'content-type': 'application/json',
    'origin': 'https://dash.cloudflare.com',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://dash.cloudflare.com/',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Microsoft Edge";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0',
    'x-atok': '1774835797-ATOKbdec469047bb159f380cbb2a4e40efad62c3779e45dda92d',
    'x-cross-site-security': 'dash',
}
s=''
for i in range(10):
    json_data = {
        'content': '148.135.125.148',
        'data': {},
        'name': f'us1v{i}.vw5s.dpdns.org',
        'proxiable': True,
        'proxied': True,
        'ttl': 1,
        'type': 'A',
        'zone_id': 'f66be7763ddd3dcf631ef2cb63197081',
        'zone_name': 'vw5s.dpdns.org',
        'settings': {},
        'comment': '',
        'tags': [],
    }
    s+=f'us1v{i}.vw5s.dpdns.org\n'
    response = requests.post(
        'https://dash.cloudflare.com/api/v4/zones/f66be7763ddd3dcf631ef2cb63197081/dns_records',
        cookies=cookies,
        headers=headers,
        json=json_data,
    )
    print(response.json())

print(s)

