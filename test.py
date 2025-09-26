import requests
import re
session = requests.Session()




qid = "723925364012911"
oid = "4042589916070305"
pid = "61577932823785"
token = "f41586a17c349f0d798739cd33fc68e7"
cookie = 'datr=flHGaKo2_94gibNRoqdOkDlm; ps_l=1; ps_n=1; sb=i1HGaB5S9oP2QO-D6ul2eAgs; locale=en_US; c_user=61577932823785; xs=38%3AR3HnsEFgAKva3g%3A2%3A1758288645%3A-1%3A-1; fr=0AuymOZH3P8k0EtUN.AWf_OrDvDMLwxRSwE_qievkS221UeGktoI2DtuLCBvZSt5KgxSU.BozVpb..AAA.0.0.BozVsH.AWfooqRXUB6QXaSSR_SSCGH24WY; presence=C%7B%22t3%22%3A%5B%5D%2C%22utc3%22%3A1758288656219%2C%22v%22%3A1%7D; wd=557x551'
# url = f"http://127.0.0.1:5000/vote?oid={oid}&qid={qid}&cookie={cookie}&token={token}"
url = "https://www.facebook.com/share/p/16kumiX3WP/"
input(url)

session.headers.update({
"accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
"accept-language": "en-US,en;q=0.9",
"cache-control": "max-age=0",
"dpr": "1",
"priority": "u=0, i",
"sec-ch-prefers-color-scheme": "dark",
"sec-ch-ua": '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
"sec-ch-ua-full-version-list": '"Chromium";v="140.0.7339.128", "Not=A?Brand";v="24.0.0.0", "Google Chrome";v="140.0.7339.128"',
"sec-ch-ua-mobile": "?0",
"sec-ch-ua-model": '""',
"sec-ch-ua-platform": '"Windows"',
"sec-ch-ua-platform-version": '"15.0.0"',
"sec-fetch-dest": "document",
"sec-fetch-mode": "navigate",
"sec-fetch-site": "none",
"sec-fetch-user": "?1",
"upgrade-insecure-requests": "1",
"user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
"viewport-width": "344",
})
response = session.get(url)
print(response.text)
open("response.html","wb").write(response.content)
options = list(set(re.findall(r'{"profile_voters":{"count":(\d+)},"id":"(\d+)","text":"(.*?)"', response.text)))
jsond   = {'status':'ok','data':[{'oid':d[1],'name':d[2],'votes':d[0]}  for d in options]}
questionID = re.search(r'"questionID":"(\d+)"',response.text)
qid = questionID.group(1) or "notfound"
jsond["qid"]=qid
print(jsond)
# print(options,qid)


# {"profile_voters":{"count":1},"id":"4042589916070305","text":"A"

# {"input":{"is_tracking_encrypted":true,"option_id":"4042589916070305","question_id":"723925364012911","tracking":[],"actor_id":"61577932823785","client_mutation_id":"4"},"scale":1,"__relay_internal__pv__IsWorkUserrelayprovider":false,"__relay_internal__pv__WorkCometIsEmployeeGKProviderrelayprovider":false}





