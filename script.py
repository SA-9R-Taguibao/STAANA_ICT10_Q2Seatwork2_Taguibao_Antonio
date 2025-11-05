from pyscript import display, document


def general_weighted_average(e):
    document.getElementById('student_info').innerHTML = ' '
    document.getElementById('summary').innerHTML = ' '
    document.getElementById('output').innerHTML = ' '
    subjects = ['English', 'Mathematics', 'Science', 'Philosophy', 'Filipino', 'ICT']
    units_subject = (5, 4, 3, 2)

    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value

    englgrade = float(document.getElementById('englgrade').value)
    mathgrade = float(document.getElementById('mathgrade').value)
    scigrade = float(document.getElementById('scigrade').value)
    philograde = float(document.getElementById('philograde').value)
    filigrade = float(document.getElementById('filigrade').value)
    compgrade = float(document.getElementById('compgrade').value)

    weighted_sum = (englgrade * units_subject[0] + 
        mathgrade * units_subject[0] + 
           scigrade * units_subject[0] + 
           philograde * units_subject[1] + 
           filigrade * units_subject[2] + 
           compgrade * units_subject[3]) 
    total_units = (units_subject[0] * 3) + units_subject[1] + units_subject[2] + units_subject[3]
    gwa = weighted_sum / total_units
    
    summary = f"""{subjects[0]}: {englgrade:.0f}
{subjects[1]}: {mathgrade:.0f}
{subjects[2]}: {scigrade:.0f}
{subjects[3]}: {philograde:.0f}
{subjects[4]}: {filigrade:.0f}
{subjects[5]}: {compgrade:.0f}
    """
    display(f'Name: {first_name} {last_name}', target="student_info")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f}', target='output', )