# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Follow = pd.DataFrame({'followee':['Alice','Bob','Bob','Donald']; 'follower':['Bob', 'Cena', 'Donald', 'Edwarde']})

result = Follow[Follow['followee'].isin(Follow['follower'])]
result = result.groupby('followee')['follower'].nunique().rest_index(name='follower')



