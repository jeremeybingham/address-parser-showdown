## Speed, load time, memory and install size

Machine: Intel(R) Core(TM) i9-9900K CPU @ 3.60GHz; 4 of 14 CPUs usable and 49 GB visible; Linux 6.18.58.1-microsoft-standard-WSL2; Python 3.13.16. Reference profile: 4 CPUs, 8 GB; a run on other hardware is not that profile.
Inputs: 100,000 strings (the shipped golden set's 2,439 strings, repeated). A figure is the median of 5 passes; the range is the fastest to the slowest pass.
Versions: doorplate 0.7.3; usaddress 0.5.16, python-crfsuite 0.9.12; libpostal 25099c506612b34b23b1bfe286ca6321fcf06f35, data_checksum a42c356d1283c7e1ff9994b6bfc0a1015956718840e1aff8a5afae7dec237762, pypostal 1.1.11.

| | doorplate | usaddress | libpostal |
|---|---|---|---|
| Strings per second, one process | 116,327 (110,401 to 117,845) | 9,036 (9,023 to 9,049) | 14,884 (14,800 to 15,160) |
| Strings per second, 4 processes | 310,011 (279,510 to 458,230) | 26,655 (25,966 to 35,472) | 43,876 (38,579 to 45,825) |
| Load time (import and first parse) | 0.003 s | 0.011 s | 3.413 s |
| Memory after loading, one process | 27 MB | 27 MB | 2,958 MB |
| Memory after 100,000 parses, one process | 29 MB | 27 MB | 2,959 MB |
| Memory after loading, 4 processes together (shared pages counted once) | 36 MB | 42 MB | 11,771 MB |
| Install size | 6.5 MB | 4.8 MB | 2,993.1 MB |

Install size covers: doorplate: package and required packages: doorplate; usaddress: package and required packages: probableparsing, python-crfsuite, usaddress; libpostal: libpostal library and model data.

Speed and cost are never folded into the Parser Score. Each call is the parser's own (`doorplate.parse_tokens`, `usaddress.parse`, `postal.parser.parse_address`), without the adapter's alignment; a process is one thread.
