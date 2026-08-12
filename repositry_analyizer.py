import requests as rq
import pandas as pd



def api():
    
    username = input("Enter the username: ")
    repositry = input("Enter the repositry name: ")
    
    url1 = f"https://api.github.com/repos/{username}/{repositry}"
    res1 = rq.get(url1)
    print(res1)
    jdata1=res1.json()
    df = pd.json_normalize(jdata1)

    url2 = f"https://api.github.com/repos/{username}/{repositry}/contributors"
    res2 = rq.get(url2)
    print(res2)
    jdata2=res2.json()
    df2 = pd.json_normalize(jdata2)
    
    #url3 = f"https://api.github.com/repos/{username}/{repositry}/commits"
    #res3 = rq.get(url3)
    #print(res3)
    #jdata3=res3.json()
    #df3 = pd.json_normalize(jdata3)
    
    return df2,df

df2,df = api()

    
def contributers(df2):
    df2 = df2["login"]
    return len(df2)
    
total=contributers(df2)

    
def cleaning(df,total):
    df= df[["full_name","stargazers_count","forks_count","open_issues_count","created_at"]]
    df["contributers"] = total
    #df["commits"] = commit
    return df

cleaned_Data = cleaning(df,total)

def dashboard(cleaned_Data):
    print("======REPO ANALYSIS======")   
         
    print("\n")
    
    print(f"repositry: {cleaned_Data["full_name"].iloc[0]}")
    #print(f"Language: {}")
    print("\n")
    
    print(f"Star_count: {cleaned_Data["stargazers_count"].iloc[0]}")
    print(f"Forks_Count: {cleaned_Data["forks_count"].iloc[0]}")
    print(f"Open_Issues: {cleaned_Data["open_issues_count"].iloc[0]}")
    
    print("\n")
    
    print(f"created_on: {cleaned_Data["created_at"].iloc[0]}")
    print(f"Contributers: {cleaned_Data["contributers"].iloc[0]}")
    
    print("\n")
    
    print("=====================")
    
dashboard(cleaned_Data)