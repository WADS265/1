import requests
from bs4 import BeautifulSoup
import time

class BaiduNewsScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
    
    def scrape_news(self, keyword, max_pages=1):
        """
        抓取百度新闻搜索结果
        
        参数:
            keyword (str): 搜索关键字
            max_pages (int): 要抓取的页数
            
        返回:
            list: 包含新闻信息的列表
        """
        news_list = []
        
        for page in range(max_pages):
            try:
                # 构造搜索URL
                url = f"https://www.baidu.com/s?rtt=1&bsst=1&cl=2&tn=news&rsv_dl=ns_pc&word={keyword}"
                if page > 0:
                    url += f"&pn={page * 10}"
                
                print(f"\n正在抓取第{page + 1}页数据，URL: {url}")
                
                # 发送HTTP请求
                response = requests.get(url, headers=self.headers)
                response.raise_for_status()  # 如果请求失败，抛出异常
                
                # 保存响应内容到文件，方便调试
                with open(f'baidu_news_response_{page + 1}.html', 'w', encoding='utf-8') as f:
                    f.write(response.text)
                
                print(f"第{page + 1}页响应内容已保存到文件：baidu_news_response_{page + 1}.html")
                
                # 解析HTML内容
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # 查找新闻条目
                news_items = soup.find_all('div', class_='c-container')
                
                print(f"第{page + 1}页共找到 {len(news_items)} 个新闻条目")
                
                for item in news_items:
                    try:
                        # 提取新闻标题
                        title = item.find('h3').text.strip()
                        
                        # 提取新闻链接
                        link = item.find('a')['href']
                        
                        # 提取新闻来源和发布时间
                        source_time = item.find('span', class_='c-color-gray').text.strip()
                        
                        # 提取新闻摘要
                        summary = item.find('span', class_='c-font-normal').text.strip()
                        
                        # 添加到新闻列表
                        news_list.append({
                            'title': title,
                            'link': link,
                            'source_time': source_time,
                            'summary': summary,
                        })
                        
                        print(f"  成功解析新闻：{title}")
                    except Exception as e:
                        print(f"  解析新闻条目时出错: {e}")
                        # 打印出错的新闻条目HTML内容
                        print(f"  出错的新闻条目HTML: {item}")
                        continue
                
                # 每页之间间隔1秒，避免过快访问被封
                if page < max_pages - 1:
                    time.sleep(1)
                
            except Exception as e:
                print(f"抓取第{page + 1}页时出错: {e}")
                break
        
        return news_list

if __name__ == '__main__':
    # 测试代码
    scraper = BaiduNewsScraper()
    news = scraper.scrape_news('西昌', max_pages=2)
    
    print(f"共抓取到{len(news)}条新闻:")
    for i, n in enumerate(news):
        print(f"\n{i + 1}. {n['title']}")
        print(f"   来源: {n['source_time']}")
        print(f"   摘要: {n['summary']}")
        print(f"   链接: {n['link']}")