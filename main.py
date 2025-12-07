import subprocess
import time
import requests

# 윈도우 ipconfig에서 본 기본 게이트웨이 적기
GATEWAY = "172.30.1.254"   # 카페에서 ipconfig에 나온 값으로 바꿔줘도 됨
TARGET_IP = "8.8.8.8"
TARGET_URL = "https://www.google.com"

def ping(host, count=4):
    # 윈도우 기준 ping -n, 리눅스/맥이면 -c로 바꿔야 함
    result = subprocess.run(
        ["ping", "-n", str(count), host],
        capture_output=True,
        text=True
    )
    return result.stdout

def test_http(url):
    start = time.time()
    r = requests.get(url, timeout=5)
    elapsed = (time.time() - start) * 1000  # ms
    return r.status_code, elapsed

def main():
    print("=== 1. AP(게이트웨이)까지 테스트 ===")
    print(ping(GATEWAY))

    print("=== 2. 인터넷(8.8.8.8)까지 테스트 ===")
    print(ping(TARGET_IP))

    print("=== 3. 웹 요청 테스트 ===")
    try:
        status, elapsed = test_http(TARGET_URL)
        print(f"{TARGET_URL} 상태 코드: {status}, 응답 시간: {elapsed:.1f} ms")
    except Exception as e:
        print("HTTP 요청 실패:", e)

if __name__ == "__main__":
    main()
