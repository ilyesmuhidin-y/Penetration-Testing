import socket, nmap3, requests,nmap


#banner erhalten und auf sotware/Version Prüfen.
def banner(ip,port,message):

    client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    client.connect((ip,port))
    client.settimeout(3)

    try:
        answer = client.recv(1024)
        if answer:
            print(answer.decode())
    except socket.timeout:
                client.sendall(message)
                answer = client.recv(1024).decode()
                return answer

answers = banner("192.168.1.212",80,b"GET / HTTP/1.1\r\nHost: 192.168.1.212\r\n\r\n" )

#print(answers)

#im falle das die Version nicht zu finden ist dieses Skript nutzen.

#software und version erkennen und  auf bekannte sicherheitslücke prüfen
scanner = nmap.PortScanner()
scanner.scan("192.168.1.212",arguments="sv --script vuln -p 80")

#gibt strukurierte inforamtionen über port, hosts und dienste
#print(scanner.csv())

#gibt vollständige Konsolenausgabe des zuletzt ausgeführten Nmap-Scans inkl. enteckte sicherheitslücken.
vuln = scanner.get_nmap_last_output()

vuln_banner = vuln.decode("utf-8",errors="replace")

for element in vuln_banner.splitlines():
    if "VULNERABLE" in element:
        print(element)



