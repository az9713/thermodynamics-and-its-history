"""Download helper for the heats task. Usage: python -X utf8 -I fetch.py URL OUTPATH [URL OUTPATH ...]
Plain urllib with a browser User-Agent (archive.org) ; retries on 429/503."""
import sys, time, urllib.request, urllib.error

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"


def fetch(url, path, ua=UA, tries=5):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ua})
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            open(path, "wb").write(data)
            return len(data)
        except urllib.error.HTTPError as e:
            print("HTTP", e.code, url)
            if e.code in (429, 503):
                time.sleep(6 * (k + 1))
                continue
            return -e.code
        except Exception as e:
            print("ERR", e, url)
            time.sleep(4)
    return -1


if __name__ == "__main__":
    a = sys.argv[1:]
    for i in range(0, len(a), 2):
        print(a[i + 1], fetch(a[i], a[i + 1]))
