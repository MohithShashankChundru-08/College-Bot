import excel_loader as fl
import embeddings as em
DataPoints_docs,BranchInfo_docs,StudentInfo_docs,AdministrationFaculty_docs,FeeStructure_docs,SalaryInfo_docs = fl.data_filtering(r'C:\Users\admin\Documents\CollegeBot\data\datapoints.xlsx')
collections_des = []
collection1_des = '''
University overall yearly statistics for VIT-AP.
Academic year level totals for 2020, 2021, 2022, 2023, 2024.
Overall placement percentage of the university.
Overall highest package of the university.
Overall average package of the university.
Total students in the university.
Total faculty in the university.
Total branches in the university.
Total classrooms, laboratories, library books, hostel capacity.
Total fee collection and total salary expenditure of the university.
Questions like: placement percentage in 2023, total students in 2022, highest package in 2024, average package in 2021, total fee collection in 2020.
'''

collection2_des = '''
Branch department program information for VIT-AP.
Branch code CSE AI DS CS IT ECE EEE ME CE BT CH AE.
Branch name Computer Science Engineering Artificial Intelligence Data Science Cyber Security Information Technology Electronics and Communication Electrical Engineering Mechanical Engineering Civil Engineering Biotechnology Chemical Engineering Aerospace Engineering.
HOD name of the branch.
Branch email of the department.
Branch description year started total students total faculty number of sections.
Branch placement percentage highest package average package.
Questions like: Who is the HOD of CSE? Who is the HOD of ECE? What is the highest package in AI? Give details of branch code DS. What is the branch email of Mechanical Engineering? Who is the HOD of Data Science?
'''

collection3_des = '''
Individual student record information for VIT-AP.
Student ID STU000001 STU000002 STU000003.
University Roll Number VITAP20200001 VITAP20200002 VITAP20200003.
Admission Number ADM00001 ADM00002 ADM00003.
Student first name last name CGPA attendance backlogs.
Student placement status internship status company placed package offered.
Student branch section semester batch academic year.
Student fee paid fee pending total fee parents names.
Questions like: What is the CGPA of student STU000001? Give details of University roll number VITAP20200002. What is the branch of admission number ADM00003? What is the placement status of STU000001? Show information for student STU000002. What is the CGPA of STU000003?
'''

collection4_des = '''
Faculty staff employee profile information for VIT-AP.
Employee ID EMP00331 EMP00333 EMP00340 EMP00350 EMP00345.
Employee name designation department subject.
Employee type teaching non-teaching qualification experience.
Employee joining date email mobile office location reporting manager.
Questions like: Who is employee EMP00331? What is the designation of EMP00333? What is the department of EMP00340? Give details of employee EMP00350. Tell me about employee EMP00345. Who is EMP00331?
'''

collection5_des = '''
Fee structure cost information for VIT-AP programs.
Academic year branch tuition fee hostel fee examination fee.
Laboratory fee library fee registration fee transportation fee miscellaneous fee.
Total annual fee for a branch in a year.
Questions like: What is the total annual fee for CSE in 2024? What is the hostel fee for AI? What is the tuition fee for Data Science? Fee structure of Mechanical Engineering.
'''

collection6_des = '''
Employee salary payroll compensation information for VIT-AP.
Employee ID EMP00331 EMP00340 net salary gross salary.
Basic salary HRA DA special allowance other allowances.
PF deduction tax deduction payment mode bank name salary account number.
Salary month salary year take-home pay.
Questions like: What is the net salary of EMP00331? What is the gross salary of employee EMP00340? What is the basic salary of EMP00331? Salary details of EMP00340.
'''
collections_des.append({'collection1 description':collection1_des})
collections_des.append({'collection2 description':collection2_des})
collections_des.append({'collection3 description':collection3_des})
collections_des.append({'collection4 description':collection4_des})
collections_des.append({'collection5 description':collection5_des})
collections_des.append({'collection6 description':collection6_des})
DataPoints_docs,BranchInfo_docs,StudentInfo_docs,AdministrationFaculty_docs,FeeStructure_docs,SalaryInfo_docs,collections_des = em.embedding(collections_des,DataPoints_docs,BranchInfo_docs,StudentInfo_docs,AdministrationFaculty_docs,FeeStructure_docs,SalaryInfo_docs)
print('Embedding done...')
em.save_to_db(DataPoints_docs,BranchInfo_docs,StudentInfo_docs,AdministrationFaculty_docs,FeeStructure_docs,SalaryInfo_docs,collections_des)
