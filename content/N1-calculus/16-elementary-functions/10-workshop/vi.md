---
title: Bức tường đã có tên
form: 2
quote: "Họ bảo sai một phần trăm lít thì có sao đâu. Mà có thấy ai cầm giẻ lau bao giờ."
by: "Cái xô"
---

Tám cái tên nằm trên bức tường nhà tắm, bên dưới là một cái xô không. Bác thợ ống nước đặt xô ở đó mà chẳng nói gì. Giáo sư Abel đang pha trà ở góc nhà, trên cái bếp nhỏ dùng để nung mỏ hàn.

Mọi thứ dưới đây bạn đều làm được ở nhà. Bạn cần hai dải giấy, một cây thước, một sợi dây chuyền, hai cái đinh và một máy tính bỏ túi. Nếu không đủ kiên nhẫn cho thí nghiệm này thì làm thí nghiệm khác, chúng không cần đến nhau.

## Phòng thí nghiệm

### 1. Mở bao nhiêu ống?

Một người khách nêu một phút tùy ý và muốn biết một con số: số lít của vòi 1, hoặc mực nước bể 3 hay bể 4 tính bằng mét. (Mực nước dưới vạch thì mang dấu trừ.) Câu trả lời đạt nếu lệch giá trị đúng chưa đến một phần trăm, tức là một phần trăm lít hay một phần trăm mét. Các ống được mở lần lượt, từ số nhỏ nhất. Không ai cho bạn biết giá trị đúng. Bạn chỉ thấy mỗi ống mang vào bao nhiêu, và tự quyết định lúc nào thì dừng.

Hãy đoán trước đã. Vòi 1 ở phút 10 cho khoảng 22 026 lít, bể 4 ở phút 10 thì thấp hơn vạch chỉ hơn nửa mét. Bên nào phải mở xa hơn?

::: {.play #enough-pipes}
![Hình 1. Bể 3 ở phút 5, từng ống một. Các ống số lẻ không thuộc bể này. Có ống mang vào 26 mét, ống sau lấy đi 21,7 mét, và cuối cùng mực nước chỉ cao hơn vạch hơn một phần tư mét.](figs/01-vi.svg)

**Hãy dừng càng sớm càng tốt, sao cho câu trả lời đúng đến một phần trăm.**

Trên màn hình: chọn vòi và phút, mở từng ống một, rồi bấm "Dừng ở đây". Trên giấy: dùng bảng dưới đây, là bể 3 ở phút 5. Lấy một tờ giấy che bảng, mở dần từng hàng, và nói "dừng" khi bạn đã chắc. Bạn nhìn vào đâu để quyết định?
:::

| Ống | Mang vào | Cộng lại |
|---:|---:|---:|
| 0 | 1,0000 | 1,0000 |
| 2 | −12,5000 | −11,5000 |
| 4 | 26,0417 | 14,5417 |
| 6 | −21,7014 | −7,1597 |
| 8 | 9,6881 | 2,5284 |
| 10 | −2,6911 | −0,1627 |
| 12 | 0,5097 | 0,3469 |
| 14 | −0,0700 | 0,2769 |
| 16 | 0,0073 | 0,2842 |
| 18 | −0,0006 | 0,2836 |

Đáp số của mọi trường hợp nằm dưới phần câu đố, kèm theo lý do.

### 2. Máy tính làm từ hai dải giấy

Cắt hai dải giấy bằng nhau, dài hơn 23 xentimét một chút. Trên cả hai dải, vạch một vạch ở đầu bên trái và ghi số 1. Rồi ghi các số từ 2 đến 10, cách số 1 những khoảng như sau:

| Số | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xentimét | 6,9 | 11,0 | 13,9 | 16,1 | 17,9 | 19,5 | 20,8 | 22,0 | 23,0 |

Bây giờ hãy tính $2\cdot3$. Đặt hai dải sát mép nhau, đẩy dải dưới sang phải cho đến khi số 1 của dải này nằm dưới số 2 của dải trên. Nhìn số 3 ở dải dưới. Phía trên là số nào?

![Hình 2. Dải dưới bắt đầu ở dưới số 2. Phía trên số 3 của dải dưới là số 6, phía trên số 4 là số 8.](figs/02-vi.svg)

Thử tiếp $2\cdot4$, $3\cdot3$ và $2\cdot5$. Với $4\cdot5$ thì dải giấy không đủ dài: số 5 nằm ra ngoài số 10. Khi ấy hãy đẩy theo chiều ngược lại, cho đến khi số *10* của dải dưới nằm dưới số 4. Phía trên số 5 bây giờ là số 2, và gấp mười lần số ấy là đáp số. Còn muốn chia, chẳng hạn $8:4$, thì làm thế nào? Chắc bạn đã nhận ra các khoảng cách ấy từ đâu mà có. Số $n$ nằm ở $10\ln n$ xentimét. Đẩy dải này dọc theo dải kia là cộng độ dài, mà với logarit thì cộng độ dài nghĩa là nhân số: $6{,}9+11{,}0=17{,}9$. Các kỹ sư từng mang trong túi những cây thước tính như thế, bằng gỗ, cho đến khi có máy tính bỏ túi.

Còn một câu hỏi nữa về hai dải giấy. Các vạch càng lúc càng sát nhau, vậy mà bước từ 1 đến 2 dài bằng bước từ 2 đến 4 và từ 4 đến 8. Vì sao?

### 3. Sợi dây chuyền và đường parabol

Sợi xích treo có đúng là không phải parabol không? Bạn có thể tự đo. Đóng hai cái đinh lên một tấm gỗ hay tấm bần, cách nhau 20 xentimét, cao bằng nhau, phía sau lót giấy. Treo một sợi dây chuyền mảnh sao cho đoạn ở giữa hai đinh dài khoảng 36 xentimét. (Phần thừa cứ để thõng ra ngoài.) Đánh dấu điểm thấp nhất, rồi đo xem dây cao hơn điểm ấy bao nhiêu, theo chiều thẳng đứng, ở chỗ đinh và ở chính giữa quãng từ điểm giữa đến đinh. Ở đây chỗ ấy cách điểm giữa 5 xentimét.

Với parabol thì quy tắc rất gọn: ra được nửa đường thì mới lên được một *phần tư* độ cao, vì $\left(\frac12\right)^2=\frac14$. Hãy chia hai độ cao bạn đo được cho nhau. Kết quả là bao nhiêu?

| Cách điểm giữa (xentimét) | Dây chuyền, $5\cosh\frac x5-5$ | Parabol qua cùng hai cái đinh |
|---:|---:|---:|
| 0 | 0 | 0 |
| 2,5 | 0,6 | 0,9 |
| 5 | 2,7 | 3,5 |
| 7,5 | 6,8 | 7,8 |
| 10 | 13,8 | 13,8 |

![Hình 3. Sợi dây chuyền trên hai cái đinh cách nhau 20 xentimét, và parabol (nét đứt) qua cùng ba điểm. Vòng tròn đánh dấu chỗ nửa đường.](figs/03-vi.svg)

Dây chuyền cho khoảng 0,20 chứ không phải 0,25. Bây giờ nhổ một cái đinh, dời ra xa cho đến khi hai đinh cách nhau 34 xentimét. Chỗ nửa đường bây giờ cách điểm giữa 8,5 xentimét. Dây võng rất ít, và thương tăng lên 0,244. Với sợi dây căng thì dùng thước khó mà thấy được chỗ khác nhau, phải là dây võng sâu mới lộ ra.

## Câu đố

Các câu từ 1 đến 3 nhắc lại những câu chuyện. Các câu từ 4 đến 6 cần một ý. Câu 7 và câu 8 khó.

1. Bốn tấm nhãn rơi khỏi tường. "Độ dốc của tôi là độ cao của chính tôi." "Tôi đổi tích thành tổng." "Ai đợi $2\pi$ phút thì lại thấy tôi như cũ." "Độ dốc của tôi tại $x$ là $\frac1{1+x^2}$." Chúng thuộc về những cái tên nào? Có một tấm hợp với hai tên. (Truyện 1, 2, 5 và 7.)
2. Bọt xà phòng cứ mỗi giờ lại tăng gấp đôi. Sau bao nhiêu giờ thì nhiều gấp một nghìn lần? (Truyện 3.)
3. Bạn chỉ biết $\ln2=0{,}693$ và $\ln3=1{,}099$. Với hai số ấy, bạn ghi được những số nào từ 4 đến 10 lên dải giấy? (Truyện 2.)
4. Có người đặt $e^{-10}$ từ vòi 1. Mở từng ống thì được 1; −10; 50; −166,7 và cứ thế, có lúc chảy tới chảy lui hơn 2700 lít, mà cuối cùng gần như chẳng còn gì. Hãy tìm một cách không cần dấu trừ nào. (Truyện 1.)
5. Trong mười phút đầu, những lúc nào nước ở bể 3 và bể 4 cao bằng nhau? (Truyện 6 và 7.)
6. Sau 100 phút, bánh xà phòng ở đâu? Xà phòng đã bơi được bao nhiêu vòng trọn vẹn, và đang ở phần tư nào của hồ? (Truyện 6.)
7. Đặt ba hình vuông bằng nhau sát cạnh nhau. Từ góc dưới bên trái, kẻ đường thẳng đến góc trên bên phải của hình thứ nhất, hình thứ hai và hình thứ ba. Ba đường ấy đi lên theo ba góc. Cộng cả ba góc lại thì đúng bằng một góc vuông. Vì sao? (Truyện 7. Các độ dốc là 1, $\frac12$ và $\frac13$.)
8. Số nào lớn hơn, $e^\pi$ hay $\pi^e$? Đừng dùng máy tính cho hai số này. Hãy nhìn hàm số $\frac{\ln x}x$ và hỏi xem hàm này lớn nhất ở đâu. (Truyện 2 và 3, cùng quy tắc đạo hàm của thương ở Chương 7.)

::: {.answers}
**Lời giải.**

1. Tấm thứ nhất là $\exp$, tấm thứ hai là $\ln$, tấm thứ tư là $\arctan$. Tấm thứ ba hợp với $\sin$ và $\cos$. (Với $\tan$ thì câu ấy cũng đúng, nhưng chỉ cần đợi $\pi$ phút.)
2. $2^x=1000$ cho $x=\frac{\ln1000}{\ln2}$, khoảng 9,97 giờ. Tức là chưa đến 10 giờ một chút, vì $2^{10}=1024$.
3. $\ln4=2\ln2=1{,}386$; $\ln6=1{,}792$; $\ln8=2{,}079$ và $\ln9=2\cdot1{,}099=2{,}198$. (Máy tính cho 2,197, vì 1,099 là số đã làm tròn.) Với 5, 7 và 10 thì phải đo thêm: chúng không phải là tích của các số 2 và số 3.
4. $e^{-10}=\frac1{e^{10}}$. Hãy mở các ống cho $+10$, ở đó không có gì bị lấy đi, rồi lấy 1 chia cho kết quả: $\frac1{22026}$, khoảng 0,000045.
5. $\sin x=\cos x$ nghĩa là $\tan x=1$. Điều đó xảy ra tại $\frac\pi4$, rồi lặp lại sau mỗi nửa vòng: ở các phút 0,785; 3,927 và 7,069. Lần kế tiếp đã quá phút 10.
6. $\frac{100}{2\pi}=15{,}9$, nên xà phòng đã bơi 15 vòng trọn vẹn. Sau đó còn lại 5,75 phút, nhiều hơn $\frac{3\pi}2=4{,}71$ và ít hơn $2\pi$. Vậy xà phòng đang ở phần tư cuối: bên phải và phía dưới. ($\cos100=0{,}862$; $\sin100=-0{,}506$.)
7. Đo các góc bằng thời gian trên đường tròn thì được $\arctan1$, $\arctan\frac12$ và $\arctan\frac13$. Hai góc sau cộng lại là $\frac\pi4$, như trong truyện 7, còn riêng góc đầu đã là $\frac\pi4$. Tất cả là $\frac\pi2$, một phần tư vòng.
8. Đạo hàm của $\frac{\ln x}x$ là $\frac{1-\ln x}{x^2}$. Đạo hàm này dương trước $e$ và âm sau $e$, nên hàm số lớn nhất tại $e$, với giá trị $\frac1e$. Vì vậy $\frac{\ln\pi}\pi<\frac1e$, tức là $e\ln\pi<\pi$, và $\pi^e<e^\pi$. (22,46 so với 23,14.)

*Mở bao nhiêu ống?* Bảng ghi số của ống cuối cùng phải mở. Bớt một ống thì câu trả lời chưa đạt.

| | Phút 1 | Phút 2 | Phút 5 | Phút 10 |
|---|---:|---:|---:|---:|
| Vòi 1 | 4 | 7 | 16 | 29 |
| Bể 3 | 4 | 6 | 14 | 28 |
| Bể 4 | 3 | 7 | 15 | 29 |

Vậy kết quả lớn hay nhỏ gần như không quan trọng. Đáp số là 22 026 lít hay chỉ nửa mét thì cũng phải mở đến ống số 29. Điều quyết định là khi nào chính các ống trở nên nhỏ, và chuyện đó hầu như chỉ phụ thuộc vào số phút: ở phút 10, các ống lớn dần cho đến ống số 10, sau đó giai thừa mới bắt đầu thắng. Ở bể 3 và bể 4, dấu đổi liên tục, và khi các ống đã bắt đầu nhỏ đi thì sai số không lớn hơn ống kế tiếp. Vậy ta dừng khi ống kế tiếp mang vào chưa đến một phần trăm lít. Ở vòi 1 thì không có gì bị lấy bớt, nên mọi ống còn đóng cộng dồn lại. Nhưng ở phút 10, từ ống số 31 trở đi, mỗi ống mang vào chưa đến một phần ba của ống trước, mà $1+\frac13+\frac19+\cdots=\frac32$. Vậy tất cả các ống ấy cộng lại nhiều nhất bằng một lần rưỡi ống kế tiếp. Với các phút khác trong bảng cũng thế.

*Hai dải giấy.* Với $8:4$ thì đặt số 4 của dải dưới nằm dưới số 8. Phía trên số 1 của dải dưới là số 2, vì lần này ta lấy 20,8 xentimét bớt đi 13,9. Từ 1 đến 2, từ 2 đến 4 và từ 4 đến 8, lần nào ta cũng nhân với 2, nên lần nào cũng cộng thêm $\ln2$.
:::

## Sổ tay của cả chương

| Truyện | Câu hỏi | Ý tưởng | Cẩn thận |
|---|---|---|---|
| 1. Vòi nước biết lớn lên | Vòi nào luôn có lưu lượng bằng số lít trong bồn? | $e^x$ là một tổng vô hạn, $e^{x+y}=e^xe^y$ | $e$ là kết quả, không ai chọn |
| 2. Cánh cửa có hai dòng chữ | Khi nào thì có $y$ lít? | $\ln$, cũng là diện tích dưới $\frac1t$ | Chỉ khi $y>0$ |
| 3. Hai mũ căn hai | $2^{\sqrt2}$ là gì? | $a^x=e^{x\ln a}$ | Chỉ khi $a>0$ |
| 4. Cuộc đua trên tường | Rốt cuộc ai thắng? | $e^x$ thắng mọi lũy thừa, $\ln$ thua mọi lũy thừa | Bên thua có thể dẫn trước rất lâu |
| 5. Lên xuống, trái phải | Bể này điều khiển bể kia thì sao? | $\cos$ và $\sin$, khoảng cách luôn là 1 | Tất cả nhờ một dấu trừ |
| 6. Lần đầu xuống đến vạch | Khi nào nước bể 3 xuống đến vạch? | $\frac\pi2$, và hết một vòng sau $2\pi$ | Độ dài của cung: tạm tin |
| 7. Một, trừ một phần ba, cộng một phần năm | Làm sao có $\pi$ từ các số lẻ? | $\arctan$ là diện tích, tổng kèm phần dư | Đúng mà chậm |
| 8. Sợi xích giữa hai cái móc | Có phải parabol không? | $\cosh$ và $\sinh$, hai nửa của $e^x$ | Hình của xích: tạm tin |
| 9. Hai con số không ngăn nào chứa | $e$ và $\pi$ nằm trong ngăn nào? | Một số nguyên giữa 0 và 1 | "Vẫn chưa thấy" chẳng chứng minh gì |

::: {.verse}
**Trên tường**

| Tám tên nay đã lên tường,
| Sau lưng bao ống, khôn lường hết đâu.
| Ai cần nước, chớ mở lâu:
| Phần dư đủ nhỏ thì âu là dừng.
|
| Xà phòng bơi mãi không ngừng,
| Xích treo đúng dáng, bọt từng dâng cao.
| Quên tên thì cũng chẳng sao:
| Cứ ra hỏi ống, ống nào cũng hay.
:::

## Cánh cửa tiếp theo

Trà còn nóng quá. Giáo sư nhúng nhiệt kế vào tách và đọc to từng phút một: 90 độ; 86,6; 83,3. Oliver muốn biết khi nào thì uống được. Điều đó giáo sư không biết. Ông chỉ nói được trà thay đổi ra sao. Căn phòng 20 độ, vậy lúc đầu trà nóng hơn căn phòng 70 độ. Ngay lúc ấy, trà nguội đi 3,5 độ mỗi phút, đúng bằng một phần hai mươi độ chênh. Lát nữa trà bớt nóng thì cũng sẽ nguội chậm hơn.

![Hình 4. Ba lần đo tách trà, và nhiệt độ của căn phòng (nét đứt). Sau phút 2 thì chưa ai đo.](figs/04-vi.svg)

Alice nhìn lên tường. Với vòi 1, mọi người cũng chỉ biết hai điều, lúc đầu có một lít và nước thay đổi ra sao, vậy mà từ đó đã sinh ra cả một hàm số. Bác thợ rút cả hai cây bút chì sau tai xuống. Nếu biết một vật bắt đầu thế nào và thay đổi thế nào, liệu có biết được ngày mai vật ấy ra sao không?
