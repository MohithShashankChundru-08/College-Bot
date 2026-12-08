import pandas as pd
import json
from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()
Secret_Key = os.getenv('MY_KEY')

def apply_condition(df,condition):
    operator = condition['operator']
    column = condition['column']
    value = condition['value']
    if operator == '>':
        new_df = df[df[column]>value]
        return new_df
    elif operator == '<':
        new_df = df[df[column]<value]
        return new_df
    elif operator == '>=':
        new_df = df[df[column]>=value]
        return new_df
    elif operator == '<=':
        new_df = df[df[column]<=value]
        return new_df
    elif operator == '==':
        new_df = df[df[column]==value]
        return new_df
    else:
        return df

def execute_analysis(status,details,all_sheets):
    if status =='valid':
        df = all_sheets[details['sheet']]
        operation = details['operation']
        if 'condition' in details:
            condition = details['condition']
            new_df = apply_condition(df,condition)
        else:
            new_df = df
        if operation == 'sum':
            final = new_df[details['column']].sum()
            return final
        elif operation == 'count':
            length = len(new_df)
            return length
        elif operation == 'average':
            final = new_df[details['column']].mean() #.round(2)
            if final:
                final = round(final,2)
            return final
        elif operation == 'max':
            final = new_df[details['column']].max()
            return final
        elif operation == 'min':
            final = new_df[details['column']].min()
            return final
        else:
            return 'I couldn’t run that calculation.'
    else:
        return 'I couldn’t run that calculation.'

def create_analysis_plan(question):
    rules = """Return ONLY one Python dict on one line.
Use exact sheet/column names. Never invent columns.
Choose by data level: Student info=student records; Branch info=branch statistics; Data Points=university yearly statistics; Fee Structure=fees; Administration & Faculty=staff; Salary info=employee salaries.
Use only columns belonging to the selected sheet.
Use the requested metric as column and explicit filters as condition.
Count students=Student ID; count employees=Employee ID.
Salary defaults to Gross Salary; use Net/Basic only if specified.
Package Offered=Student info; branch Average/Highest Package=Branch info; yearly university summaries=Data Points.
For year-wise branch averages from student records, use Student info.
highest/max, lowest/min, total/sum, average/average, how many/count.
Verify all column names before output.
branch names: ('CSE':'Computer Science Engineering','AI':'Artificial Intelligence','DS':'Data Science','CS':'Cyber Security','IT':'Information Technology','ECE':'Electronics and Communication','EEE':'Electrical Engineering','ME':'Mechanical Engineering','CE':'Civil Engineering','BT':'Biotechnology','CH':'Chemical Engineering','AE':'Aerospace Engineering')
for all sheets, use only these branch names in output, Never invent branch names, if the column name is branch code then it contains short forms of branch esle full forms.
Omit condition entirely when no filter exists. Never output an empty condition."""

    prompt = f'''User question: {question}
Available sheets and columns:
Student info: Student ID, Branch, Gender, Batch, Academic Year, Year of Study, Section, Semester, City, State, Hostel/Day Scholar, Scholarship, Total Fee, Fee Paid, Fee Pending, Attendance %, CGPA, Backlogs, Placement Status, Internship Status, Company Placed, Package Offered
Branch info: Branch Code, Branch Name, Total Students, Total Faculty, Number of Sections, HOD Name, Placement Percentage, Highest Package, Average Package
Data Points: Academic Year, Total Branches, Total Students, Total Faculty, Total Classrooms, Total Laboratories, Library Books, Hostel Capacity, Placement Percentage, Highest Package, Average Package, Total Fee Collection, Total Salary Expenditure
Fee Structure: Academic Year, Branch, Tuition Fee, Hostel Fee, Total Annual Fee
Administration & Faculty: Employee ID, Employee Name, Department, Designation, Employee Type, Subject, Qualification, Experience (Years)
Salary info: Employee ID, Employee Name, Department, Designation, Employee Type, Basic Salary, Gross Salary, Net Salary

OUTPUT:
{{"sheet":"...","column":"...","operation":"<count|sum|average|min|max>","condition":{{"column":"...","operator":"< >|<|>=|<=|== >","value":...}}}}
Omit condition entirely when no filter exists. Never output an empty condition.
Without filter:
{{"sheet":"Student info","column":"Student ID","operation":"count"}}
With filter:
{{"sheet":"Student info","column":"CGPA","operation":"average","condition":{{"column":"Branch","operator":"==","value":"CSE"}}}}
Omit condition when unnecessary.
in output, give only one condition if needed.'''
    api = genai.Client(api_key=Secret_Key)
    result = api.models.generate_content(
        model="gemini-3.5-flash",
        config=types.GenerateContentConfig(
            temperature=0,
        ),
        contents=(rules,prompt)
    )

    return result.text

def validate_plan(details,all_sheets):
    if isinstance(details, str):
        details = json.loads(details)
    status = 'invalid'
    if details['operation'] in ["count", "sum", "average", "min", "max"]:
        if details["sheet"] in all_sheets:
            if details["column"] in all_sheets[details["sheet"]].columns:
                status ='valid'
    return status,details
