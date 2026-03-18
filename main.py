import os
import json
import time
from dotenv import load_dotenv
from scraper import get_wanted_jobs_detail
from schema import JobPosting
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

def main():
    print("원티드에서 최신 공고를 수집 중입니다...")
    raw_texts = get_wanted_jobs_detail()
    
    if not raw_texts:
        print("수집된 공고가 없습니다.")
        return

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite", 
        temperature=0
    )
    
    structured_llm = llm.with_structured_output(JobPosting)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "당신은 채용 공고 전문 분석가입니다. 제공된 텍스트에서 정보를 추출하여 정해진 형식의 JSON으로 반환하세요. 항목이 없으면 빈 리스트([])나 빈 문자열(\"\")로 두세요."),
        ("human", "{text}")
    ])

    chain = prompt | structured_llm

    target_texts = raw_texts[:5] 
    final_results = []
    
    print(f"할당량 관리를 위해 상위 {len(target_texts)}개만 분석을 시작합니다.")

    for i, text in enumerate(target_texts):
        try:
            print(f"[{i+1}/{len(target_texts)}] 분석 요청 중...")
            refined_job = chain.invoke({"text": text})
            
            if not refined_job.is_newbie_eligible:
                print(f" 스킵: [{refined_job.company}] 공고는 신입 지원 불가 (요구 경력: {refined_job.experience})")
                
                if i < len(target_texts) - 1:
                    time.sleep(10)
                continue
            
            # Pydantic 객체를 Dictionary로 변환
            job_dict = refined_job.model_dump(exclude={"is_newbie_eligible"})
            final_results.append(job_dict)
            print(f"{refined_job.company} 분석 완료")
            
            if i < len(target_texts) - 1:
                print("할당량 보호를 위해 15초간 대기합니다...")
                time.sleep(15) 
                
        except Exception as e:
            if "429" in str(e):
                print("할당량이 초과되었습니다. 내일 다시 시도하거나 모델을 더 낮은 사양(8b)으로 바꿔야 합니다.")
                break 
            else:
                print(f"{i+1}번 공고 분석 중 오류 발생: {e}")

    # 중간에 끊겨도 성공한 건 저장됨
    with open("wanted_jobs.json", "w", encoding="utf-8") as f:
        json.dump(final_results, f, ensure_ascii=False, indent=2)
    
    print(f"\n작업 완료. {len(final_results)}개의 데이터가 'wanted_jobs.json'에 저장되었습니다.")

if __name__ == "__main__":
    main()