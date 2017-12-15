data                       | twitter.gold  | twitter.silver   | twitter.biased |  yelp.gold       |  yelp.silver     | yelp.biased        
---------------------------| ------------  | --------------   | -------------- |  ---------       |  -----------     | -----------        
len(train_data.text)       | 8129          | 8244             | 7244           |  12566           |  12566           | 11566           
len(test_data.text)        | 2822          | 2893             | 1893           |  2975            |  2975            | 1975            
all_B_over_U               | 0.25617375781 | 0.25617375781    | 0.25617375781  |  0.0113831143885 |  0.0113831143885 | 0.0113831143885    
maxlen                     | 36            | 36               | 36             |  857             |  857             | 857             
shape of training data     | 7316          | 7419             | 6519           |  11309           |  11309           | 10409           
shape of validation data   | 813           | 825              | 725            |  257             |  257             | 157             
shape of testing data      | 2822          | 2893             | 1893           |  2975            |  2975            | 1975            
length of index2tokens     | 2062          | 2080             | 1782           |  9101            |  9065            | 8580            
embeddings found for       | 1978          | 1995             | 1707           |  8932            |  8898            | 8428            
embeddings not found for   |  84           |  85              |  75            |   169            |   167            |  152            
shape of embeddings_matrix | (2062, 200)   | (2080, 200)      | (1782, 200)    |  (9101, 300)     |  (9065, 300)     | (8580, 300)     
                                                                                                
twitter.gold   | freq
---------------|-----
freq '1.0,0.0' | 5494
freq '0.0,0.0' | 875
freq '0.0,1.0' | 10
freq '1.0,1.0' | 1750


twitter.silver | freq
---------------|-----
freq '1.0,0.0' | 5494
freq '0.0,0.0' | 1000
freq '1.0,1.0' | 1750


twitter.biased | freq
---------------|-----
freq '1.0,0.0' | 5494
freq '1.0,1.0' | 1750


yelp.gold | freq
----------|-----
freq '1.0,0.0'  | 5667
freq '0.0,0.0'  | 999
freq '0.0,1.0'  | 1
freq '1.0,1.0'  | 5899
freq 'line 257' | found a class with 1 item only, trying to sparsify on biased alone


yelp.silver | freq
------------|-----
freq '1.0,0.0' | 5667
freq '0.0,0.0' | 1000
freq '1.0,1.0' | 5899


yelp.biased | freq
------------|-----
freq '1.0,0.0' | 5667
freq '1.0,1.0' | 5899


