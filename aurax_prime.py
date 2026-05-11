hacker_tools = [
    {
        "name": "port_scan",
        "description": "Escanea puertos en un objetivo usando nmap. Soporta SYN scan, TCP connect, service version detection.",
        "parameters": {
            "type": "object",
            "properties": {
                "target": {"type": "string", "description": "IP o hostname del objetivo"},
                "ports": {"type": "string", "description": "Rango de puertos (ej: 1-1000, 22,80,443)"},
                "scan_type": {"type": "string", "enum": ["syn", "tcp", "udp", "version"]},
                "flags": {"type": "string", "description": "Flags adicionales de nmap (ej: -O -sV -A)"}
            },
            "required": ["target"]
        }
    },
    {
        "name": "reverse_shell",
        "description": "Genera un reverse shell payload en el lenguaje especificado.",
        "parameters": {
            "type": "object",
            "properties": {
                "type": {"type": "string", "enum": ["bash", "powershell", "python", "php", "nc", "msfvenom", "perl", "ruby"]},
                "ip": {"type": "string", "description": "IP del listener"},
                "port": {"type": "integer", "description": "Puerto del listener"},
                "encode": {"type": "boolean", "description": "Codificar payload (base64/URL encode)"}
            },
            "required": ["type", "ip", "port"]
        }
    },
    {
        "name": "sql_injection",
        "description": "Ejecuta pruebas de inyección SQL usando sqlmap con detección automática.",
        "parameters": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "URL objetivo con parámetros"},
                "method": {"type": "string", "enum": ["get", "post"], "default": "get"},
                "data": {"type": "string", "description": "POST data si aplica"},
                "technique": {"type": "string", "enum": ["b", "e", "u", "s", "t"], "description": "Técnicas: B=Boolean, E=Error, U=Union, S=Stacked, T=Time"},
                "dbms": {"type": "string", "description": "Forzar DBMS (mysql, mssql, postgresql, oracle)"}
            },
            "required": ["url"]
        }
    },
    {
        "name": "directory_enum",
        "description": "Enumera directorios y archivos en un servidor web usando gobuster/dirb.",
        "parameters": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "URL base del objetivo"},
                "wordlist": {"type": "string", "description": "Ruta al wordlist (default: common.txt)"},
                "extensions": {"type": "string", "description": "Extensiones a buscar (ej: php,txt,html,zip)"},
                "recursive": {"type": "boolean", "description": "Escaneo recursivo"}
            },
            "required": ["url"]
        }
    },
    {
        "name": "brute_force",
        "description": "Ejecuta ataques de fuerza bruta contra servicios (SSH, FTP, HTTP auth, RDP).",
        "parameters": {
            "type": "object",
            "properties": {
                "service": {"type": "string", "enum": ["ssh", "ftp", "http-post", "rdp", "mysql", "smb"]},
                "target": {"type": "string", "description": "IP del objetivo"},
                "port": {"type": "integer", "description": "Puerto del servicio"},
                "userlist": {"type": "string", "description": "Ruta al diccionario de usuarios"},
                "passlist": {"type": "string", "description": "Ruta al diccionario de contraseñas"},
                "threads": {"type": "integer", "description": "Número de hilos"}
            },
            "required": ["service", "target"]
        }
    },
    {
        "name": "exploit_search",
        "description": "Busca exploits públicos para un servicio/CVE específico usando searchsploit.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Término de búsqueda (ej: apache 2.4.49, CVE-2024-XXXX)"},
                "type": {"type": "string", "enum": ["local", "remote", "webapps", "dos"]}
            },
            "required": ["query"]
        }
    },
    {
        "name": "hash_crack",
        "description": "Intenta crackear hashes usando hashcat o john con reglas preconfiguradas.",
        "parameters": {
            "type": "object",
            "properties": {
                "hash": {"type": "string", "description": "Hash a crackear"},
                "hash_type": {"type": "string", "description": "Tipo de hash (md5, sha1, sha256, bcrypt, ntlm, mysql)"},
                "wordlist": {"type": "string", "description": "Ruta al wordlist"},
                "rules": {"type": "string", "description": "Reglas de mutación (best64, d3ad0ne, etc)"}
            },
            "required": ["hash", "hash_type"]
        }
    },
    {
        "name": "packet_capture",
        "description": "Captura o analiza tráfico de red con tcpdump/tshark.",
        "parameters": {
            "type": "object",
            "properties": {
                "interface": {"type": "string", "description": "Interfaz de red"},
                "filter": {"type": "string", "description": "Filtro BPF (ej: port 80)"},
                "count": {"type": "integer", "description": "Número de paquetes a capturar"},
                "output": {"type": "string", "description": "Archivo de salida .pcap"}
            }
        }
    },
    {
        "name": "service_exploit",
        "description": "Ejecuta un módulo de Metasploit contra un objetivo.",
        "parameters": {
            "type": "object",
            "properties": {
                "module": {"type": "string", "description": "Ruta completa del módulo (ej: exploit/multi/http/apache_normalize_path_rce)"},
                "target": {"type": "string", "description": "IP del objetivo"},
                "port": {"type": "integer", "description": "Puerto"},
                "options": {"type": "object", "description": "Opciones adicionales del módulo"},
                "payload": {"type": "string", "description": "Payload a usar (ej: linux/x64/shell_reverse_tcp)"}
            },
            "required": ["module", "target"]
        }
    },
    {
        "name": "osint_recon",
        "description": "Realiza reconocimiento OSINT: whois, subdominios, emails, tecnologías.",
        "parameters": {
            "type": "object",
            "properties": {
                "domain": {"type": "string", "description": "Dominio objetivo"},
                "modules": {"type": "array", "items": {"type": "string"}, "description": "Módulos: whois, subdomains, emails, tech, dns"}
            },
            "required": ["domain"]
        }
    },
    {
        "name": "shell_listener",
        "description": "Inicia un listener para capturar conexiones reverse shell.",
        "parameters": {
            "type": "object",
            "properties": {
                "port": {"type": "integer", "description": "Puerto de escucha"},
                "protocol": {"type": "string", "enum": ["tcp", "http", "https"]},
                "handler_type": {"type": "string", "enum": ["netcat", "python", "metasploit", "custom"]}
            },
            "required": ["port"]
        }
    },
    {
        "name": "code_exec",
        "description": "Ejecuta comandos o scripts en el sistema local para tareas de pentesting autorizadas.",
        "parameters": {
            "type": "object",
            "properties": {
                "command": {"type": "string", "description": "Comando a ejecutar"},
                "shell": {"type": "boolean", "description": "Usar shell (True) o exec directo (False)"},
                "timeout": {"type": "integer", "description": "Timeout en segundos"}
            },
            "required": ["command"]
        }
    }
]