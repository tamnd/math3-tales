---
title: Bức tường đã có tên
form: 2
quote: "Họ bảo sai một phần trăm lít thì có sao đâu. Mà có thấy ai cầm giẻ lau bao giờ."
by: "Cái xô"
---

Tám cái tên nằm trên bức tường nhà tắm, bên dưới là một cái xô không. Bác thợ ống nước đặt xô ở đó mà chẳng nói gì. Giáo sư Abel, người vẫn đi cùng Alice và Oliver, đang pha trà ở góc nhà, trên cái bếp nhỏ dùng để nung mỏ hàn.

Mọi thứ dưới đây bạn đều làm được ở nhà. Bạn cần hai dải giấy, một cây thước, một sợi dây chuyền, hai cái đinh và một máy tính bỏ túi. Nếu không đủ kiên nhẫn cho thí nghiệm này thì làm thí nghiệm khác, chúng không cần đến nhau.

## Phòng thí nghiệm

### 1. Mở bao nhiêu ống?

Một người khách đặt một xô nước từ một trong các vòi vô tận: vòi 1, bể 3 hoặc bể 4, ở phút do khách chọn. Xô nước đạt nếu chỉ lệch giá trị đúng chưa đến một phần trăm lít. (Nếu các ống lấy đi nhiều hơn chảy vào thì trong sổ, xô nước mang dấu trừ.) Các ống được mở lần lượt, từ số nhỏ nhất. Không ai cho bạn biết giá trị đúng. Bạn chỉ thấy mỗi ống mang vào bao nhiêu, và tự quyết định lúc nào thì dừng.

Hãy đoán trước đã. Vòi 1 ở phút 10 cho khoảng 22 026 lít, bể 4 ở phút 10 thì chỉ hơn nửa lít, lại mang dấu trừ. Bên nào phải mở xa hơn?

::: {.play #enough-pipes}
![Hình 1. Bể 3 ở phút 5, từng ống một. Các ống số lẻ không thuộc bể này. Có ống mang vào 26 lít, ống sau lấy đi 21,7 lít, và cuối cùng chỉ còn hơn một phần tư lít.](figs/01-vi.svg)

**Hãy dừng càng sớm càng tốt, sao cho xô nước đúng đến một phần trăm lít.**

Trên màn hình: chọn vòi và phút, mở từng ống một, rồi bấm "Dừng ở đây". Trên giấy: dùng bảng dưới đây, là bể 3 ở phút 5. Lấy một tờ giấy che bảng, mở dần từng hàng, và nói "dừng" khi bạn đã chắc. Bạn nhìn vào đâu để quyết định?
:::

| Ống | Mang vào | Trong xô |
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

Đáp số của mọi trường hợp nằm dưới phần câu đố, kèm theo lí do.

### 2. Máy tính làm từ hai dải giấy

Cắt hai dải giấy bằng nhau, dài hơn 23 xentimét một chút. Trên cả hai dải, vạch một vạch ở đầu bên trái và ghi số 1. Rồi ghi các số từ 2 đến 10, cách số 1 những khoảng như sau:

| Số | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xentimét | 6,9 | 11,0 | 13,9 | 16,1 | 17,9 | 19,5 | 20,8 | 22,0 | 23,0 |

Bây giờ hãy tính $2\cdot3$. Đặt hai dải sát mép nhau, đẩy dải dưới sang phải cho đến khi số 1 của dải này nằm dưới số 2 của dải trên. Nhìn số 3 ở dải dưới. Phía trên là số nào?

![Hình 2. Dải dưới bắt đầu ở dưới số 2. Phía trên số 3 của dải dưới là số 6, phía trên số 4 là số 8.](figs/02-vi.svg)

Thử tiếp $2\cdot4$, $3\cdot3$ và $2\cdot5$. Rồi thử chia: muốn tìm $8:4$ thì làm thế nào? Chắc bạn đã nhận ra các khoảng cách ấy từ đâu mà có. Số $n$ nằm ở $10\ln n$ xentimét. Đẩy dải này dọc theo dải kia là cộng độ dài, mà với logarit thì cộng độ dài nghĩa là nhân số: $6{,}9+11{,}0=17{,}9$. Các kĩ sư từng mang trong túi những cây thước tính như thế, bằng gỗ, cho đến khi có máy tính bỏ túi.

Còn một câu hỏi nữa về hai dải giấy. Các vạch càng lúc càng sát nhau, vậy mà bước từ 1 đến 2 dài bằng bước từ 2 đến 4 và từ 4 đến 8. Vì sao?

### 3. Sợi dây chuyền và đường parabol

Sợi xích treo có đúng là không phải parabol không? Bạn có thể tự đo. Đóng hai cái đinh lên một tấm gỗ hay tấm bần, cách nhau 20 xentimét, cao bằng nhau, phía sau lót giấy. Treo một sợi dây chuyền mảnh sao cho đoạn ở giữa hai đinh dài khoảng 36 xentimét. (Phần thừa cứ để thõng ra ngoài.) Đánh dấu điểm thấp nhất, rồi đo xem dây cao hơn điểm ấy bao nhiêu, theo chiều thẳng đứng, ở chỗ cách điểm giữa 5 xentimét và ở chỗ đinh.

Với parabol thì quy tắc rất gọn: ra được nửa đường thì mới lên được một *phần tư* độ cao, vì $\left(\frac12\right)^2=\frac14$. Hãy chia hai độ cao bạn đo được cho nhau. Kết quả là bao nhiêu?

| Cách điểm giữa (xentimét) | Dây chuyền, $5\cosh\frac x5-5$ | Parabol qua cùng hai cái đinh |
|---:|---:|---:|
| 0 | 0 | 0 |
| 2,5 | 0,6 | 0,9 |
| 5 | 2,7 | 3,5 |
| 7,5 | 6,8 | 7,8 |
| 10 | 13,8 | 13,8 |

![Hình 3. Sợi dây chuyền trên hai cái đinh cách nhau 20 xentimét, và parabol (nét đứt) qua cùng ba điểm. Đo ở chỗ có vòng tròn.](figs/03-vi.svg)

Dây chuyền cho khoảng 0,20 chứ không phải 0,25. Bây giờ nhổ một cái đinh, dời ra xa cho đến khi hai đinh cách nhau 34 xentimét. Dây võng rất ít, và thương tăng lên 0,244. Với sợi dây căng thì dùng thước khó mà thấy được chỗ khác nhau, phải là dây võng sâu mới lộ ra.

## Câu đố

Các câu từ 1 đến 3 nhắc lại những câu chuyện. Các câu từ 4 đến 6 cần một ý. Câu 7 và câu 8 khó.

1. Bốn tấm nhãn rơi khỏi tường. "Độ dốc của tôi là độ cao của chính tôi." "Tôi đổi tích thành tổng." "Ai đợi $2\pi$ phút thì lại thấy tôi như cũ." "Độ dốc của tôi tại $x$ là $\frac1{1+x^2}$." Chúng thuộc về những cái tên nào? Có một tấm hợp với hai tên. (Truyện 1, 2, 5 và 7.)
2. Bọt xà phòng cứ mỗi giờ lại tăng gấp đôi. Sau bao nhiêu giờ thì nhiều gấp một nghìn lần? (Truyện 3.)
3. Bạn chỉ biết $\ln2=0{,}693$ và $\ln3=1{,}099$. Với hai số ấy, bạn ghi được những số nào từ 4 đến 10 lên dải giấy? (Truyện 2.)
4. Có người đặt $e^{-10}$ từ vòi 1. Mở từng ống thì được 1; −10; 50; −166,7 và cứ thế, có lúc chảy tới chảy lui hơn 2700 lít, mà cuối cùng gần như chẳng còn gì. Hãy tìm một cách không cần dấu trừ nào. (Truyện 1.)
5. Trong mười phút đầu, những lúc nào nước ở bể 3 và bể 4 cao bằng nhau? (Truyện 6 và 7.)
6. Sau 100 phút, bánh xà phòng ở đâu? Xà phòng đã bơi được bao nhiêu vòng trọn vẹn, và đang ở phần tư nào của hồ? (Truyện 6.)
7. Đặt ba hình vuông bằng nhau sát cạnh nhau. Từ góc dưới bên trái, kẻ đường thẳng đến góc trên bên phải của hình thứ nhất, hình thứ hai và hình thứ ba. Ba đường ấy đi lên theo ba góc. Cộng cả ba góc lại thì đúng bằng một góc vuông. Vì sao? (Truyện 7. Các độ dốc là 1, $\frac12$ và $\frac13$.)
8. Số nào lớn hơn, $e^\pi$ hay $\pi^e$? Đừng dùng máy tính cho hai số này. Hãy nhìn hàm số $\frac{\ln x}x$ và hỏi xem hàm này lớn nhất ở đâu. (Truyện 2 và 3.)

::: {.answers}
**Lời giải.**

1. Tấm thứ nhất là $\exp$, tấm thứ hai là $\ln$, tấm thứ tư là $\arctan$. Tấm thứ ba hợp với $\sin$ và $\cos$. (Với $\tan$ thì câu ấy cũng đúng, nhưng chỉ cần đợi $\pi$ phút.)
2. $2^x=1000$ cho $x=\frac{\ln1000}{\ln2}$, khoảng 9,97 giờ. Tức là chưa đến 10 giờ một chút, vì $2^{10}=1024$.
3. $\ln4=2\ln2=1{,}386$; $\ln6=1{,}792$; $\ln8=2{,}079$ và $\ln9=2{,}197$. Với 5, 7 và 10 thì phải đo thêm: chúng không phải là tích của các số 2 và số 3.
4. $e^{-10}=\frac1{e^{10}}$. Hãy mở các ống cho $+10$, ở đó không có gì bị lấy đi, rồi lấy 1 chia cho kết quả: $\frac1{22026}$, khoảng 0,000045.
5. $\sin x=\cos x$ nghĩa là $\tan x=1$. Điều đó xảy ra tại $\frac\pi4$, rồi lặp lại sau mỗi nửa vòng: ở các phút 0,785; 3,927 và 7,069. Lần kế tiếp đã quá phút 10.
6. $\frac{100}{2\pi}=15{,}9$, nên xà phòng đã bơi 15 vòng trọn vẹn. Sau đó còn lại 5,75 phút, nhiều hơn $\frac{3\pi}2=4{,}71$ và ít hơn $2\pi$. Vậy xà phòng đang ở phần tư cuối: bên phải và phía dưới. ($\cos100=0{,}862$; $\sin100=-0{,}506$.)
7. Đo các góc bằng thời gian trên đường tròn thì được $\arctan1$, $\arctan\frac12$ và $\arctan\frac13$. Hai góc sau cộng lại là $\frac\pi4$, như trong truyện 7, còn riêng góc đầu đã là $\frac\pi4$. Tất cả là $\frac\pi2$, một phần tư vòng.
8. Đạo hàm của $\frac{\ln x}x$ là $\frac{1-\ln x}{x^2}$. Đạo hàm này dương trước $e$ và âm sau $e$, nên hàm số lớn nhất tại $e$, với giá trị $\frac1e$. Vì vậy $\frac{\ln\pi}\pi<\frac1e$, tức là $e\ln\pi<\pi$, và $\pi^e<e^\pi$. (22,46 so với 23,14.)

*Mở bao nhiêu ống?* Bảng ghi số của ống cuối cùng phải mở. Bớt một ống thì xô nước chưa đạt.

| | Phút 1 | Phút 2 | Phút 5 | Phút 10 |
|---|---:|---:|---:|---:|
| Vòi 1 | 4 | 7 | 16 | 29 |
| Bể 3 | 4 | 6 | 14 | 28 |
| Bể 4 | 3 | 7 | 15 | 29 |

Vậy kết quả lớn hay nhỏ gần như không quan trọng. Được 22 026 lít hay được nửa lít thì cũng phải mở đến ống số 29. Điều quyết định là khi nào chính các ống trở nên nhỏ, và chuyện đó hầu như chỉ phụ thuộc vào số phút: ở phút 10, các ống lớn dần cho đến ống số 10, sau đó giai thừa mới bắt đầu thắng. Ở bể 3 và bể 4, dấu đổi liên tục, và khi các ống đã bắt đầu nhỏ đi thì sai số không lớn hơn ống kế tiếp. Vậy ta dừng khi ống kế tiếp mang vào chưa đến một phần trăm lít. Với vòi 1 thì phần dư không chỉ có ống kế tiếp, nên hãy nhìn xa thêm một hai ống nữa.

*Các bước trên dải giấy.* Từ 1 đến 2, từ 2 đến 4 và từ 4 đến 8, lần nào ta cũng nhân với 2, nên lần nào cũng cộng thêm $\ln2$.
:::

## Sổ tay của cả chương

| Truyện | Câu hỏi | Ý tưởng | Cẩn thận |
|---|---|---|---|
| Tấm nhãn | Vòi nào có lưu lượng bằng chính mực nước? | $e^x$ là một tổng vô hạn, $e^{x+y}=e^xe^y$ | $e$ là kết quả, không ai chọn |
| Đường về | Khi nào thì có $y$ lít? | $\ln$, cũng là diện tích dưới $\frac1t$ | Chỉ khi $y>0$ |
| Giữa các vạch | $2^{\sqrt2}$ là gì? | $a^x=e^{x\ln a}$ | Chỉ khi $a>0$ |
| Cuộc đua | Rốt cuộc ai thắng? | $e^x$ thắng mọi lũy thừa, $\ln$ thua mọi lũy thừa | Bên thua có thể dẫn trước rất lâu |
| Hai bể cãi nhau | Bể này điều khiển bể kia thì sao? | $\cos$ và $\sin$, khoảng cách luôn là 1 | Tất cả nhờ một dấu trừ |
| Lần cạn đầu tiên | Khi nào bể 3 cạn? | $\frac\pi2$, và hết một vòng sau $2\pi$ | Độ dài của cung: tạm tin |
| Những đồng xu | Làm sao có $\pi$ từ các số lẻ? | $\arctan$ là diện tích, tổng kèm phần dư | Đúng mà chậm |
| Sợi xích | Có phải parabol không? | $\cosh$ và $\sinh$, hai nửa của $e^x$ | Hình của xích: tạm tin |
| Cái tủ | $e$ và $\pi$ nằm trong ngăn nào? | Một số nguyên giữa 0 và 1 | "Vẫn chưa thấy" chẳng chứng minh gì |

::: {.verse}
**Trên tường**

| Trên tường tám cái tên ngồi,
| Sau lưng ống chạy xa xôi không cùng.
| Muốn xô nước đúng để dùng?
| Phần dư đủ nhỏ thì đừng mở thêm.
|
| Xà phòng bơi suốt ngày đêm,
| Xích treo đúng dáng, bọt mềm dâng cao.
| Quên tên thì cũng chẳng sao:
| Hỏi đường ống ấy, ống nào cũng thưa.
:::

## Cánh cửa tiếp theo

Trà còn nóng quá. Giáo sư nhúng nhiệt kế vào tách và đọc to từng phút một: 90 độ; 86,6; 83,3. Oliver muốn biết khi nào thì uống được. Điều đó giáo sư không biết. Ông chỉ nói được trà thay đổi ra sao: ở lúc đầu tiên, trà nguội đi 3,5 độ mỗi phút, bằng một phần hai mươi chỗ nóng hơn so với căn phòng. Lát nữa trà bớt nóng thì cũng sẽ nguội chậm hơn.

![Hình 4. Ba lần đo tách trà, và nhiệt độ của căn phòng (nét đứt). Sau phút 2 thì chưa ai đo.](figs/04-vi.svg)

Alice nhìn lên tường. Với vòi 1, mọi người cũng chỉ biết nước thay đổi ra sao, vậy mà từ một dòng ấy đã sinh ra cả một hàm số. Bác thợ rút cả hai cây bút chì sau tai xuống. Nếu chỉ biết một vật thay đổi thế nào, liệu có biết được ngày mai vật ấy ra sao không?
