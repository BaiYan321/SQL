# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Events = pd.DataFrame({'business_id': [1,3,1,2,3,1,2], \
    'event_type':['reviews','reviews','ads', 'ads', 'ads','page views', 'page views'],\
    'occurrences':[7,3,11,7,6,3,12]})

avg = Events.groupby('event_type', as_index=False).agg(avg_occ=('occurrences', 'mean'))
m = Events.merge(avg, on='event_type')
a = m[m['occurrences'] > m['avg_occ']].groupby('business_id', as_index=False).size()
a[a['size'] > 1][['business_id']]

