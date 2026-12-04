# MILAB 홈페이지 초안

이 파일은 공개 검색 결과에 기반한 비공식 리뉴얼 초안입니다. 실제 연구실 홈페이지를 변경하거나 배포하지 않았습니다.

## 미리보기
`index.html`을 브라우저에서 열면 됩니다. 별도의 설치, 서버, 빌드 명령이 필요하지 않습니다.

## GitHub Pages 배포
1. https://github.com/new 에서 새 Public 저장소를 생성합니다. 테스트 이름은 `milab-website` 등으로 지정합니다.
2. `index.html`과 이 README 파일을 저장소 최상위에 업로드하고 main 브랜치에 커밋합니다.
3. Settings > Pages > Build and deployment > Source: Deploy from a branch > main / (root) > Save를 선택합니다.
4. Pages 설정 화면에 표시되는 배포 URL을 엽니다. 보통 `https://계정명.github.io/milab-website/` 형태입니다.
5. 공식 도메인 연결은 연구실 및 학교의 승인과 DNS 설정 변경 후 진행합니다. 기존 사이트는 그때까지 그대로 유지합니다.

## 수정 방법
- `index.html`에서 `const publications`, `const news`, `const software` 배열을 수정합니다.
- 연구 분야, 사람, 갤러리, 연락처는 HTML 본문에서 수정합니다.
- 사진 추가 시 사용 권한을 확인하고 저장소에 직접 업로드한 뒤 상대경로로 연결합니다.
- 원본 사이트 접근이 제한되어 전체 구성원, 논문, 사진 등은 아직 이전하지 않았습니다. 공개 전 정보와 링크를 검수하고 비공식 초안 문구를 승인에 맞게 변경하세요.

## 출처
- https://kimchi.yonsei.ac.kr/default/01/01.php (People)
- https://kimchi.yonsei.ac.kr/default/02/01.php (Research)
- https://kimchi.yonsei.ac.kr/default/03/01.php (Publication)
- https://kimchi.yonsei.ac.kr/default/04/02.php (News)
- https://kimchi.yonsei.ac.kr/default/05/01.php (Gallery)
- https://kimchi.yonsei.ac.kr/default/06/01.php (Software)
- https://docs.github.com/en/pages/quickstart (배포 방법)
