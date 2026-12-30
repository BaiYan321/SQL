# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Enrollments = pd.DataFrame({'student_id': [2,2,1,1,3,3,3], \
    'course_id':[2,3,1,2,1,2,3],\
    'grade':[95,95,90,99,80,75,82]})

Enrollments['rk'] = Enrollments.groupby(['student_id'])