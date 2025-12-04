from app.scraper import BaiduNewsScraper

# 测试爬虫模块
if __name__ == '__main__':
    # 创建爬虫实例
    scraper = BaiduNewsScraper()
    
    # 测试关键词"成都"，抓取2页数据
    print("开始测试爬虫模块，关键词：成都")
    print("=" * 50)
    
    try:
        # 运行数据抓取
        news_list = scraper.scrape_news('成都', max_pages=2)
        
        # 打印抓取结果
        print(f"共抓取到 {len(news_list)} 条新闻数据：")
        print("=" * 50)
        
        for i, news in enumerate(news_list, start=1):
            print(f"\n{i}. {news['title']}")
            print(f"   来源: {news['source_time']}")
            print(f"   摘要: {news['summary']}")
            print(f"   链接: {news['link']}")
            
        print("\n" + "=" * 50)
        print("爬虫模块测试完成！")
        
    except Exception as e:
        print(f"爬虫模块测试失败：{e}")