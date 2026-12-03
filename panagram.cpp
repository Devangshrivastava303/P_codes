#include<iostream>
#include<string>
#include<cctype>
using namespace std;
int main(){
        int n;
        cin>>n;
        string s;
        cin>>s;
        int cnt[26]={0};
        for (char c :s ){
            c=tolower(c);
            cnt[c-'a']++;
        } 
        for (int i=0; i<26;i++){
            if (cnt[i]==0){
                cout<<"NO"<<endl;
                return 0;
            }
        }
        cout<<"YES"<<endl;
        return 0;
}