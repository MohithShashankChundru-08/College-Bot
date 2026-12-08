import pandas as pd
import process as pr
def data_filtering(filename):
    all_sheets = pd.read_excel(filename, sheet_name=None)
    DataPoints_docs=[]
    BranchInfo_docs=[]
    StudentInfo_docs=[]
    AdministrationFaculty_docs=[]
    FeeStructure_docs=[]
    SalaryInfo_docs=[]
    for sheet,df in all_sheets.items():
            if sheet=='Data Points':
                for j,row in df.iterrows():
                    text = f'''
                            Academic Year: {row['Academic Year']}
                            Placement Percentage: {row['Placement Percentage']}
                            '''
                    metadata = {
                                'Sheet': sheet,
                                'Row': j,
                                'Academic Year': row['Academic Year'],
                                'Total Branches': row['Total Branches'],
                                'Total Students': row['Total Students'],
                                'Total Faculty': row['Total Faculty'],
                                'Highest Package': row['Highest Package'],
                                'Average Package': row['Average Package'],
                                'Total Administration Staff': row['Total Administration Staff'],
                                'Total Teaching Staff': row['Total Teaching Staff'],
                                'Total Non-Teaching Staff': row['Total Non-Teaching Staff'],
                                'Students Per Branch': row['Students Per Branch'],
                                'Students Per Section': row['Students Per Section'],
                                'Total Sections': row['Total Sections'],
                                'New Branches Added': row['New Branches Added'],
                                'Total Classrooms': row['Total Classrooms'],
                                'Total Laboratories': row['Total Laboratories'],
                                'Library Books': row['Library Books'],
                                'Hostel Capacity': row['Hostel Capacity'],
                                'Boys Hostel Capacity': row['Boys Hostel Capacity'],
                                'Girls Hostel Capacity': row['Girls Hostel Capacity'],
                                'Total Fee Collection': row['Total Fee Collection'],
                                'Total Salary Expenditure': row['Total Salary Expenditure']
                                }
                    pr.process(text,pr.sanitize_metadata(metadata),DataPoints_docs)
            elif sheet=='Branch info':
                for j,row in df.iterrows(): 
                    text = f'''
                            Branch Code: {row['Branch Code']}
                            Branch Name: {row['Branch Name']}
                            Branch Description: {row['Branch Description']}
                            HOD Name: {row['HOD Name']}
                            Highest Package: {row['Highest Package']}
                            '''
                    metadata = {
                                'Sheet': sheet,
                                'Row': j,
                                'Branch Code': row['Branch Code'],
                                'Branch Name': row['Branch Name'],
                                'HOD Name': row['HOD Name'],
                                'Year Started at VIT-AP': row['Year Started at VIT-AP'],
                                'Total Students': row['Total Students'],
                                'Total Faculty': row['Total Faculty'],
                                'Number of Sections': row['Number of Sections'],
                                'Branch Email': row['Branch Email'],
                                'Placement Percentage': row['Placement Percentage'],
                                'Average Package': row['Average Package']
                                }
                    pr.process(text,pr.sanitize_metadata(metadata),BranchInfo_docs)
            elif sheet=='Student info':
                for j,row in df.iterrows():
                    text = f'''
                            Student ID: {row['Student ID']}
                            University Roll Number: {row['University Roll Number']}
                            Admission Number: {row['Admission Number']}
                            First Name: {row['First Name']}
                            Last Name: {row['Last Name']}
                            Branch: {row['Branch']}
                            Father's Name: {row["Father's Name"]}
                            Mother's Name: {row["Mother's Name"]}
                            Placement Status: {row['Placement Status']}
                            Company Placed: {row['Company Placed']}
                            Package Offered: {row['Package Offered']}
                            '''
                    metadata = {
                                'Sheet': sheet,
                                'Row': j,
                                'Student ID': row['Student ID'],
                                'University Roll Number': row['University Roll Number'],
                                'Admission Number': row['Admission Number'],
                                'First Name': row['First Name'],
                                'Last Name': row['Last Name'],
                                'Gender': row['Gender'],
                                'Date of Birth': row['Date of Birth'],
                                'Email': row['Email'],
                                'Mobile Number': row['Mobile Number'],
                                'Batch': row['Batch'],
                                'Academic Year': row['Academic Year'],
                                'Section': row['Section'],
                                'Semester': row['Semester'],
                                'Year of Study': row['Year of Study'],
                                'Guardian Contact': row['Guardian Contact'],
                                'City': row['City'],
                                'State': row['State'],
                                'Country': row['Country'],
                                'Hostel/Day Scholar': row['Hostel/Day Scholar'],
                                'Blood Group': row['Blood Group'],
                                'Admission Category': row['Admission Category'],
                                'Scholarship': row['Scholarship'],
                                'Fee Paid': row['Fee Paid'],
                                'Fee Pending': row['Fee Pending'],
                                'Total Fee': row['Total Fee'],
                                'Attendance': row['Attendance %'],
                                'CGPA': row['CGPA'],
                                'Backlogs': row['Backlogs']
                                }
                    pr.process(text,pr.sanitize_metadata(metadata),StudentInfo_docs)
            elif sheet=='Administration & Faculty':
                for j,row in df.iterrows():
                    text = f'''
                            Employee ID: {row['Employee ID']}
                            Employee Name: {row['Employee Name']}
                            Department: {row['Department']}
                            Designation: {row['Designation']}
                            Subject: {row['Subject']}
                            '''
                    metadata = {
                                'Sheet': sheet,
                                'Row': j,
                                'Employee ID': row['Employee ID'],
                                'Employee Name': row['Employee Name'],
                                'Designation': row['Designation'],
                                'Subject': row['Subject'],
                                'Gender': row['Gender'],
                                'Employee Type': row['Employee Type'],
                                'Qualification': row['Qualification'],
                                'Experience (Years)': row['Experience (Years)'],
                                'Joining Date': row['Joining Date'],
                                'Email': row['Email'],
                                'Mobile Number': row['Mobile Number'],
                                'Office Location': row['Office Location'],
                                'Employment Status': row['Employment Status'],
                                'Reporting Manager': row['Reporting Manager']
                                }
                    pr.process(text,pr.sanitize_metadata(metadata),AdministrationFaculty_docs)
            elif sheet=='Fee Structure':
                for j,row in df.iterrows():
                    text = f'''
                            Branch: {row['Branch']}
                            Academic Year: {row['Academic Year']}
                            '''
                    metadata = {
                                'Sheet': sheet,
                                'Row': j,
                                'Branch': row['Branch'],
                                'Academic Year': row['Academic Year'],
                                'Total Annual Fee': row['Total Annual Fee'],
                                'Tuition Fee': row['Tuition Fee'],
                                'Hostel Fee': row['Hostel Fee'],
                                'Examination Fee': row['Examination Fee'],
                                'Laboratory Fee': row['Laboratory Fee'],
                                'Library Fee': row['Library Fee'],
                                'Registration Fee': row['Registration Fee'],
                                'Transportation Fee': row['Transportation Fee'],
                                'Miscellaneous Fee': row['Miscellaneous Fee']
                                }
                    pr.process(text,pr.sanitize_metadata(metadata),FeeStructure_docs)
            else:
                for j,row in df.iterrows():
                    text = f'''
                            Employee ID: {row['Employee ID']}
                            Employee Name: {row['Employee Name']}
                            Department: {row['Department']}
                            Designation: {row['Designation']}
                            Net Salary: {row['Net Salary']}
                            Gross Salary: {row['Gross Salary']}
                            '''
                    metadata = {
                                'Sheet': sheet,
                                'Row': j,
                                'Employee ID': row['Employee ID'],
                                'Employee Name': row['Employee Name'],
                                'Designation': row['Designation'],
                                'Employee Type': row['Employee Type'],
                                'Basic Salary': row['Basic Salary'],
                                'HRA': row['HRA'],
                                'DA': row['DA'],
                                'Special Allowance': row['Special Allowance'],
                                'Other Allowances': row['Other Allowances'],
                                'PF Deduction': row['PF Deduction'],
                                'Tax Deduction': row['Tax Deduction'],
                                'Payment Mode': row['Payment Mode'],
                                'Bank Name': row['Bank Name'],
                                'Salary Account Number': row['Salary Account Number'],
                                'Salary Month': row['Salary Month'],
                                'Salary Year': row['Salary Year']
                                }
                    pr.process(text,pr.sanitize_metadata(metadata),SalaryInfo_docs)
    return DataPoints_docs,BranchInfo_docs,StudentInfo_docs,AdministrationFaculty_docs,FeeStructure_docs,SalaryInfo_docs