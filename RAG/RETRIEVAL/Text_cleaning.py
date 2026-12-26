Text_cleaning.py
from langchain_community.document_loaders import PyPDFLoader,TextLoader
import re

# %%
data=TextLoader("note.txt",encoding='utf-8')
data=data.load()[0].page_content

# %% [markdown]
# # 1.lower()

# %%
data=data.lower().strip()
data

# %% [markdown]
# # 2. Remove Extra spaces

# %%
# data=re.sub(r"\s+"," ",data).strip()
# # data=re.sub(r"\s{2,}"," ",data).strip()
# data

# %% [markdown]
# # 3. Removing special characters

# %%
# data=re.sub(r"[^\w\s.]","",data)
# # data=re.sub(r"[^a-z0=9 .]","",data)

# data

# %% [markdown]
# # 4.Remove url

# %%
# .com , .org , .in, .co
 
data=re.sub(r'https?://\S+', '', data)
# data=re.sub(r'https?://www\.[a-zA-Z0-9]+\.[a-zA-Z0-9]{2,}',"",data)
data

# %% [markdown]
# # 5. Remove html tags

# %%
data=re.sub(r'<[^>]+>', '', data)
# data=re.sub(r'<?[^A-Za-z. ]+',"",data)
data

# %% [markdown]
# # 6. Remove duplicate sentence

# %%
# data_list = re.split(r'[.!?,]', data)
# print(data_list)

# %%
# data_list=re.split(r'\n\n',data)
# data_list

# %%
# update_list=set(data_list)
# update_list

# update_list=[]
# for data in data_list:
#     if data not in update_list:
#         update_list.append(data)
# data=" ".join(update_list)
# data

# %%
data_list = re.split(r'\n+', data)

update_list = []

for text in data_list:
    text = text.strip()

    if text and text not in update_list:
        update_list.append(text)

data = "\n".join(update_list)

print(data)

# %%
# pip install nltk

# %%
# pip install spacy

# %% [markdown]
# # 7. Handling emojis Emojies

# %%
print(ord('🤷'))
print(chr(129335))

# %%
# pip install emoji

# %%
import emoji

# %%
list_data=emoji.demojize(data)
list_data

# %%
list_data=emoji.replace_emoji(data,'')
list_data

# %%
# pip install contractions

# %%
pip install textblob

# %% [markdown]
# # 8.EXPANDING THE WORDS

# %%
import contractions
# CONTRACTION use for expanding the words  

# %%
s='''
i've basic idea about gen Ai and ML.asap I'll become a pro in this domain.
'''
result=contractions.fix(s)
result

# %% [markdown]
# # 9.CORRECT THE WORDS

# %%
from textblob import TextBlob

# %%
s="I'm good in machie leaning"
text=TextBlob(s)
text.correct()

# %% [markdown]
# # 10 REMOVING PUNCTUATIONS

# %%
import string
punc=string.punctuation
punc

# %%
re.sub(f'[{punc}]'," ",data)

# %% [markdown]
# class with 10 instance menthod
# 11. to dispaly the cleaned method


