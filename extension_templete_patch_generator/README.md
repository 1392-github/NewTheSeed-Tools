# Extension templete patch generator
확장 프로그램의 Templete patch 파일을 생성합니다.
diff-match-patch가 필요합니다.
## 사용법
명령줄 인수로 사용하기
```
python main.py <원본템플릿폴더> <새템플릿폴더> <결과폴더>
```
원본템플릿폴더: 원본 NewTheSeed의 templetes 폴더의 경로를 지정합니다.  
새템플릿폴더: 수정한 templetes 폴더의 경로를 지정합니다.  
결과폴더: 패치 파일이 저장될 폴더를 지정합니다.  
인수 없이 실행하면 실행 중 stdin으로 인수를 입력받습니다.