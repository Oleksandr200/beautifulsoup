import httpx
import pandas as pd
from bs4 import BeautifulSoup


class ScrapyVacancies:
    def __init__(self):
        self.url = "https://jobs.dou.ua/vacancies/?category=Python"  # 'https://www.work.ua/jobs-remote-python/'
        self.headers = {
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
            "Accept-Language": "uk-UA,uk;q=0.9,en-US;q=0.8,en;q=0.7",
        }

    def fetch_vacancies(self):
        response = httpx.get(self.url, headers=self.headers)
        print(response.status_code)
        return response.text

    def safe_to_csv(self, data, filename="vacancies.csv"):
        df = pd.DataFrame(data)
        print(df)
        df.to_csv(filename, index=False)
        print(f"Saved {len(data)} vacancies to {filename}.")

    def safe_to_json(self, data, filename="vacancies.json"):
        df = pd.DataFrame(data)
        df.to_json(filename, orient="records", force_ascii=False)
        print(f"Saved {len(data)} vacancies to {filename}.")

    def parse_vacancies(self):
        html_content = self.fetch_vacancies()
        soup = BeautifulSoup(html_content, "html.parser")
        # print(soup.get_text())
        job_postings = soup.find_all("li", class_="l-vacancy")

        vacancies = []
        for job in job_postings:
            title = job.find("a", class_="vt").text.strip()
            company = job.find("a", class_="company").text.strip()
            salary_tag = job.find("span", class_="salary")
            salary = salary_tag.text.strip() if salary_tag else "-"
            vacancies.append({"Title": title, "Company": company, "Salary": salary})

        self.safe_to_csv(vacancies)
        self.safe_to_json(vacancies)
        return vacancies


scrapy = ScrapyVacancies()
scrapy.parse_vacancies()
