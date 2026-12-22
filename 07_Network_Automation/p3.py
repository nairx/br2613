import dns.resolver

domain = "broadridge.sharepoint.com"

answers = dns.resolver.resolve(domain,"A")

for answer in answers:
    print("IP Address: ",answer)