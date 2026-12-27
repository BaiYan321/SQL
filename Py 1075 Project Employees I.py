# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Project = pd.DataFrame({'project':[1, 1, 1, 2, 2], \
    'employee_id':[1,2,3,1,4]})
Employee = pd.DataFrame({'employee_id':[1,2,3,4], \
    'name':['Khaled', 'Ali', 'John', 'Doe'], \
    'experience_years': [3,2,1,2]})

result = Project.merge(Employee, how='left', on='employee_id')[['project_id', 'experience_years']]
result.groupby('project_id', as_index=False)['experience_years'].mean().rename(columns={'experience_years':"average_years"}).round({'average_years': 2})