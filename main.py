import requests
from bs4 import BeautifulSoup
import datetime  # Thêm dòng này

def get_latest_news():
    url = "https://nchmf.gov.vn/kttv/vi-VN/1/index.html"
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        response = requests.get(url, headers=headers)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')
        results = []
        # Lấy các link thuộc chuyên mục dự báo
        for link in soup.find_all('a', href=True):
            href = link['href']
            title = link.get_text(strip=True)
            if '/vi-VN/1/' in href and len(title) > 30:
                full_url = href if href.startswith('http') else "https://nchmf.gov.vn" + href
                if not any(d['link'] == full_url for d in results):
                    results.append({'title': title, 'link': full_url})
        return results
    except:
        return []

if __name__ == "__main__":
    # Sửa lại dòng print này
    now = datetime.datetime.now().strftime('%d/%m/%Y %H:%M')
    print(f"--- DANH SÁCH TIN KTTV MỚI NHẤT ({now}) ---")
    
    news_list = get_latest_news()
    if not news_list:
        print("Không tìm thấy dữ liệu. Anh hãy kiểm tra lại kết nối mạng.")
    else:
        for idx, news in enumerate(news_list[:5]):
            print(f"{idx+1}. {news['title']}")
            print(f"   Link: {news['link']}\n")
    print("--------------------------------------------------")