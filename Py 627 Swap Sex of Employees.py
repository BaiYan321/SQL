# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Salary = pd.DataFrame({'id':[1,2,3,4,], \
    'name':['A','B','C','D'], \
    'sex': ['f', 'm', 'f', 'm'], \
    'salary': [2500, 1500, 5500, 500]})

Salary['sex'] = Salary['sex'].map({'m': 'f', 'f': 'm'})

# 2. np.where
# salary['sex'] = np.where(salary['sex'] == 'm', 'f', 'm')