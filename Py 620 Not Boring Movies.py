# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Cinema = pd.DataFrame({'id':[1,2,3,4,5], \
    'movie':['War','Science', 'Irish', 'Ice song', 'House card'], \
    'description':['great 3D', 'fiction', 'boring', 'Fantacy', 'Interesting'], \
    'rating':[8.9, 8.5, 6.2, 8.6, 9.1]})

result = Cinema[(Cinema['id']%2!=0) & (Cinema['description']!='boring')].sort_values(by='rating', ascending=False)


