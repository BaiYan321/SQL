# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Enrollments = pd.DataFrame({'user_id': [1,1,2,2,3,3,4,4,5,5,5,5], \
    'post_id':[1,1,1,4,4,4,4,3,3,2,2,5,5],\
    'action_date':['2019-07-01','2019-07-01','2019-07-01','2019-07-04','2019-07-04','2019-07-04','2019-07-04','2019-07-02','2019-07-02','2019-07-04','2019-07-04','2019-07-04','2019-07-04'], \
    'action': ['view','like','share','view','report','view','report','view','report','view','report','view','report'], \
    'extra':[ '', '', '', '', 'spam', '', 'spam', '', 'spam', '', 'racism', '', 'racism']})
