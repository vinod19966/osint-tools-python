import whois

domain = input("Enter domain: ")

info = whois.whois(domain)

print("Domain:", info.domain_name)
print("Registrar:", info.registrar)
print("Creation date:", info.creation_date)
