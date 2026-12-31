import dns.resolver


def dns_resolver(domainip,record):

    domain_ip = domainip
    records = record


    for record in records:
        print(f"{record} record:")

    try:
        if record == "PTR":
            answers = dns.resolver.resolve_address(domain_ip)

        else:
            answers = dns.resolver.resolve(domain_ip,record)

        if len(answers) == 0:
            print("no records received investigate the issue")

        else:
            for answer in answers:
                    return answer

    except dns.resolver.NoAnswer:
            return "no records founded"

    except Exception as ex:
            return f"{ex} Error occurred no record founded"

ans= dns_resolver("192.168.1.212",["PTR"])
print(ans)








