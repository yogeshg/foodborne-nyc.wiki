# 1. Introduction
We want to identify Foodborne disease outbreaks if they are mentioned on social media.
Social media is serving as a platform for people to voice their grievances to a large audience.
This decentralized platform means that DOHMH, which would earlier get direct calls from agrieved members
of a society, can get more information from such platforms but at a cost of mining and monitoring
vast amounts of data for a much rarer event.

We aim to make this work easier for the specialists by limiting the scope of what they have to assess by
using state of the art methods in machine learning.

## 1.1 Current State
In a previous work [TODO: Who all?] discussed a keyword based filter that the DOHMH uses to
monitor such restaurant reviews on Yelp. This data was collected over years and some of it was hand annotated
by DOHMH.

## 1.2 Dataset
We work with a Gold standard labelled data set of about 1300 [TODO: Confirm] yelp reviews that
was hand annotated by DOHMH epidimiologists [TODO: Confirm title].

## 1.2 Challenges
The major challenges of this task include

1. Limited labelled data
As is typical to social media, Yelp also has a lot of data for reviews.
But for training our classifier we only have a limited set of labelled data to work with.
If we train a rather complex model with lots of parameters to do the desired classification
task, we can be in run into problems with sparsity of that data. Treating a document as a
bag of words gives us a very sparse vector space. In particular, if we have the word "vomit"
in our labelled dataset strongly associated to food-borne disease, we can expect our classifier
to mark any future reference of vomit to get flagged, but we cannot reasonably expect similar
behavior for the word "barf" until it is individually learned.

# 2. Prior Work
We describe some of these methods in the following sections

## 2.1 Word Vectors
Mikolov et al came with a novel technique to capture the language model of the vast amount of information
present on the internet by representing each word by a vector [citation needed]. These word vectors project
each word in a (300 - dimensional) space where words that co-occur in contexts more often are put together closer.

## 2.2 Convolutional Neural Networks
Convolutional layers in Neural Networks have been used to get information about near-by pieces in sequences. For example, 2D Convolutions in Images, 1D Convolutions in Speech processing and NLP. In NLP domain, Convolutional filters essentially translate to n-grams.

## 3. Design

Our network consists of the following components:

### 3.1 Word embeddings
Although we cannot use a lot of data to train a very complex neural network,
We could use the unlabelled data to train the language model as described by [mikolov et al].
In fact, to train the language model, we can use the entire internet. We can then apply this
sort of dimensionality reduction on all our data -- training and testing. This gives us word vectors
and eventually document representations in a much denser space and thus reduces the complexity
of the rest of our network. We use the standard word embeddings made available by [mikolov et al]
trained on the entire internet [TODO: ensure and cite] and fine tune them to our set of
yelp reviews.

### 3.2 Convolutional Layers
We apply a stack of convolutional layers to the word vectors. A 1-D convolutional layer with
a filter size of n, applied on a sequence of 300-sized vectors has nx300 parameters. This
is equivalent to considering all n-grams in the sequence. The convolutional layers give us a
convenient way to look at one of the most fundamental features in NLP domain.

[Diagram showing how an n-size 1-D conv layer looks like]

### 3.3 LogSumExp Pooling
We apply LogSumExp pooling on the output of the Convolutional layers. Average pooling aggregates
the outputs of n-grams by taking a simple average. Because of geometry of the embeddings space
such an averaging might give us a vector that might not have much intuitive meaning. This
creates features that do not have meaning in the 300 Dimensional space and also promotes
more correlated feature. A simple way to go around this is to take Max-Pooling. But the problem
with this is that now the gradient flows only through the maximum value filter and not through
the others, decreasing the speed and efficacy of the Gradient Descent algorithm. We can find
a good trade off in the LogSumExp-Pooling layer where the output is near the maximum of the
filters and the gradient flows through the filters in proportion to the soft max of their output.

[math for gradient descent in LogSumExp-Pooling]

### 3.4 Dropout layers
According to [Deeplearning book, Chapter 7, Article 7.12]:
> (Srivastava et al., 2014) provides a computationally inexpensive but
powerful method of regularizing a broad family of models. To a ﬁrst approximation,
dropout can be thought of as a method of making bagging practical for ensembles
of very many large neural networks. Bagging involves training multiple models,
and evaluating multiple models on each test example. This seems impractical
when each model is a large neural network, since training and evaluating such
networks is costly in terms of runtime and memory. It is common to use ensembles
of ﬁve to ten neural networks—Szegedy et al. (2014a) used six to win the ILSVRC—
but more than this rapidly becomes unwieldy. Dropout provides an inexpensive
approximation to training and evaluating a bagged ensemble of exponentially many
neural networks.

### 3.5 Other Hyperparameters

## 4. Experiments

We do a forward search of the hyper parameter space for our model and come up with the following results:

### 4.1 l2-regularization, Dropouts improve results

We experiment with 
For this experiment we contol for kernel sizes at [1,2,3], number of filters at 5
and pooling layer as logsumexp. We experiment with different values of regularization
and get the best results for regularization at 0.001. Although this value is a marginally
less than no regularization, we keep the regularization to account for bias-variance
trade off.

regularization|trainable_params|max_val_auc
:-------------|---------:|-------:
0             |     9031 | 88.96%
0.0001        |     9031 | 85.92%
0.001         |     9031 | 88.39%
0.01          |     9031 | 87.74%


### 4.2 Best results for 4-grams

We experimented with 5 filters, keeping a 0.5 dropout rate.
For unigrams we kept no l2 regularization and we notice high accuracy for unigrams.
But the slope of loss function is in steps, perhaps each step when the model
discovers a new key word. The accuracy curve is also flat, below 50%,
until 300 iterations. We increase the l2 regularization to 0.001 for 2-5 grams
abd we get the best validation area under curve for 4-grams. However, we do
notice that accuracy is higher for 5-grams.

kernel_sizes|trainable_params|max_val_auc
:-----------|------:|-------:
[1]*        | 1511  | 89.66%
[1,2]       | 4521  | 87.78%
[1,2,3]     | 9031  | 86.00%
[1,2,3,4]   | 15041 | 89.43%
[1,2,3,4,5] | 22551 | 87.24%

[More details](v-kernel_sizes.csv)

[View results](v-kernel_sizes.md)


### 4.3 Number of filters

We experimented keeping kernel sizes the same at [1,2,3] and varying the number
of filters from 5 to 100 and get the best results for 50 filters

num_filters|trainable_params|max_val_auc
----------:|---------------:|----------:
5          | 9031           | 87.74%
10         | 18061          | 88.58%
25         | 45151          | 89.14%
50         | 90301          | 89.83%
100        | 180601         | 88.31%

[More details](v-num_filters.csv)

[View results](v-num_filters.md)


### 4.4 Log sumexp pooling vs. Max Pooling

For different amounts of l2 regularization, we can notice that logsumexp pooling
consistently gives us better results than max pooling. For this experiment we kept
kernel sizes fixed at [1,2,3,4].

regularization | logsumexp_pooling | max_pooling
:--------------|------------------:|------------:
0              |     89.02%        |     87.74%
0.0001         |     88.59%        |     86.74%
0.001          |     88.42%        |     87.88%
0.01           |     87.52%        |     87.15%

[More details](v-pooling.csv)

[View results](v-pooling.md)


### 4.5 Training the model on Twitter

## 5. Visualization of the model

We explore what happens behind the scenes for out model and come out with the following observations

### 5.1 Mathematics behind the model

### 5.2 Results
Add a few True Positives and other categories and discuss


### 5.97 Filters closest to which words?

### 5.98 Word Embeddings -- Effect of fine tuning

### 5.99 Inaccurate classifications

## 6. Conclusion

The major contributions of this project are following:

### 6.1 Use of Word vectors to extend the domain of reviews

### 6.2 Demonstration of the model for both Twitter and Yelp

### 6.3 Method to visualize the results of classification
Enables the specialists in DOHMH to quickly identify the most relevant part of the classification.

