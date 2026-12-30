# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Books = pd.DataFrame({'book_id': [2,2,3,1,4], \
    'name':["Kalila And Demna","28 Letters","The Hobbit", "13 Reasons Why","The Hunger Games"],\
    'available_from':['2010-01-01','2011-05-02','2019-06-10','2019-06-01', '2008-07-03']})

Activity = pd.DataFrame({'order_id':[1,2,3,4,5,6,7], \
    'book_id': [1,1,3,4,4,5,5], \
    'quantity':[2,1,8,6,5,9,8], \
    'dispatch_date':['2018-07-26','2018-11-02','2019-06-11','2019-06-05', '2019-06-20','2009-02-02','2010-04-13'], \
})

