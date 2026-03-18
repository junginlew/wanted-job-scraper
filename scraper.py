import requests
from datetime import datetime, timedelta

def get_wanted_jobs_detail():
    url = "https://www.wanted.co.kr/api/v4/jobs"
    
    params = {
        "country": "kr",
        "tag_type_ids": [660, 872, 873, 669], 
        "job_sort": "job.latest_order",
        "years": "0", 
        "locations": ["seoul.gangnam-gu", "seoul.seocho-gu", "gyeonggi.seongnam-si"],
        "employment_types": "job.employment_type.regular", 
        "limit": 20,
        "offset": 0
    }
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    response = requests.get(url, params=params, headers=headers)
    
    if response.status_code != 200:
        return []

    jobs = response.json().get("data", []) #없으면 빈 리스트 반환
    collected_jobs = []

    for job in jobs:
        position = job.get("position", "")
        if "인턴" in position:
            continue
            
        job_id = job.get("id")
        detail_url = f"https://www.wanted.co.kr/api/v4/jobs/{job_id}"
        detail_response = requests.get(detail_url, headers=headers)
        
        if detail_response.status_code == 200:
            detail_data = detail_response.json().get("job", {})
            job_detail_info = detail_data.get("detail", {})
            
            raw_text = f"""
            회사명: {detail_data.get('company', {}).get('name')}
            포지션: {detail_data.get('position')}
            주요업무: {job_detail_info.get('main_tasks')}
            자격요건: {job_detail_info.get('requirements')}
            우대사항: {job_detail_info.get('preferred_points')}
            혜택 및 복지: {job_detail_info.get('benefits')}
            회사소개: {job_detail_info.get('intro')}
            마감일: {detail_data.get('due_time')}
            근무지: {detail_data.get('address', {}).get('full_location')}
            링크: https://www.wanted.co.kr/wd/{job_id}
            """
            collected_jobs.append(raw_text)

    return collected_jobs