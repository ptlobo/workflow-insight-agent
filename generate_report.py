from openai import OpenAI
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def generate_report(results):
        #-------------------------------------------
        # 1. Connect to LM Studio
        #-------------------------------------------
        client = OpenAI(
                base_url="http://127.0.0.1:1234/v1",
                api_key="LM_Studio"
        )

        #-------------------------------------------
        # 2. Load the prompt template
        #-------------------------------------------
        TEMPLATE_PATH = BASE_DIR/"prompts"/"report_prompt.txt"
        with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
                prompt_template = f.read()

        #-------------------------------------------
        # 3. Read all sheets in the Excel Workbook
        #-------------------------------------------

        #EXCEL_PATH = "/Users/pallavilobo/PycharmProjects/workflow_insight_agent/output/operations_report.xlsx"
        #all_sheets = pd.read_excel("/Users/pallavilobo/PycharmProjects/workflow_insight_agent/output/operations_report.xlsx",
        #                           sheet_name=None)

        # all_sheets is a dictionary with the key being the sheet name and the corresponding value being the table within
        # that sheet
        #print(all_sheets['Total number of tasks'].to_string(index=False))
        #print(all_sheets['Number of tasks by status'].to_string(index=False))

        # But we will not use the Excel workbook because this just duplicates our work. We can just use the data directly by
        # calling the analyze_tasks function from the analyze_data.py program

        #----------------------------------------------
        # 3. Retrieve data points from analyze_data.py
        #----------------------------------------------

        prompt = (prompt_template.replace("{total_tasks_table}", results[0].to_string(index=False))
                                  .replace("{tasks_by_status_table}", results[1].to_string(index=False))
                                  .replace("{tasks_by_team_table}", results[2].to_string(index=False))
                                  .replace("{open_high_priority_table}", results[3].to_string(index=False))
                   )


        #----------------------------------------------
        # 4. Call the LLM
        #----------------------------------------------

        system_prompt = "You are an operations analyst."

        response = client.chat.completions.create(
                model="qwen2.5-coder-7b-instruct",
                messages=[{"role":"system", "content":system_prompt},
                          {"role":"user", "content":prompt}],
                temperature=0.2,
                max_tokens=3000
        )

        report = response.choices[0].message.content.strip()
        return report

if __name__ == "__main__":
     print("This module is intended to be imported by main.py")



