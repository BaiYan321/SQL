# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Project = pd.DataFrame({'project_id':[1, 1, 1, 2, 2], \
    'employee_id':[1,2,3,1,4]})
Employee = pd.DataFrame({'employee_id':[1,2,3,4], \
    'name':['Khaled', 'Ali', 'John', 'Doe'], \
    'experience_years': [3,2,1,2]})

m = Project.merge(Employee, on='employee_id')
m = m[m['experience_years'] == m.groupby('project_id')['experience_years'].transform('max')]
