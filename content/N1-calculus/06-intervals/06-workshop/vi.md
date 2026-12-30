---
title: Phòng thí nghiệm trong căn lều
form: 2
quote: "Cái bàn có cập kênh đâu. Tại cái sàn đấy chứ."
by: "Alice, đang chui dưới gầm bàn"
---

Hôm cuối của kỳ nghỉ, phải quét lều. Bác Imsoll bắt đầu từ cửa, vì xưa nay bác làm xong việc này mới sang việc khác, nên đến trưa mới sạch được một mét. Những thứ vướng chổi được dồn hết lên bàn bếp: một cây thước, một sợi dây chun, và một chiếc hộp của cửa hàng bán dây. Cửa hàng đã chịu thua, gửi đến bốn sợi dây cho chọn, "dành cho khách không biết mình muốn gì". Bạn cứ thử thoải mái. Chỉ xin đừng động đến cái nồi súp. Hôm nay đến lượt bác Imsoll rửa nồi.

## Phòng thí nghiệm

### 1. Bốn sợi dây trong hộp

Bốn sợi dây dài 100, 30, 10 và 1 mét. Một sợi dây dùng được cho một con dốc nếu hai người bất kỳ đứng cách nhau chưa đến một sợi dây thì độ cao chênh nhau chưa đến 10 mét, dù họ đứng *ở đâu*. Có bốn con dốc cần dây. Trong các công thức, $x$ tính bằng kilômét, còn độ cao tính bằng mét.

- Đường lên lều, từ cây cầu đến nhà nguyện.
- Bờ dốc có độ cao $100\sqrt x$, với $x$ từ 0 đến 1. Ngay chỗ bắt đầu, bờ dựng đứng.
- Bức tường có độ cao $100/x$, với $x$ đến 1. Đầu mút ở 0 bị thiếu.
- Ngọn đồi có độ cao $10x^2$, với $x$ từ 0 trở đi. Phía bên kia không có đầu mút.

Bạn chọn dây trước. Sau đó Oliver mới đi tìm hai người làm hỏng sợi dây ấy.

::: {.play #four-ropes}
![](figs/01-vi.svg)

**Trong bốn con dốc, con dốc nào có dây dùng được trong hộp?** Hãy viết ra bốn chữ "có" hoặc "không". Rồi chọn một con dốc, một sợi dây, và cho Oliver đi tìm.

Trên giấy thì đây là trò chơi cho hai người. Một người chọn con dốc và sợi dây. Người kia tìm hai chỗ gần nhau hơn độ dài sợi dây mà độ cao chênh nhau từ 10 mét trở lên. Tìm được thì sợi dây ấy bị loại, và thử tiếp sợi ngắn hơn.
:::

Đây là những gì Oliver tìm ra. Mỗi số cho biết hai người mà Oliver chọn đứng cao thấp chênh nhau bao nhiêu mét, dù họ cách nhau chưa đến một sợi dây. Với đường lên lều và bờ dốc thì không có cặp nào tệ hơn. Với bức tường và ngọn đồi thì không có cặp nào là tệ nhất: Oliver thấy đủ thì dừng, chứ muốn chênh 1000 mét cũng tìm được. Dây nào dùng được thì in đậm.

| Con dốc | 100 m | 30 m | 10 m | 1 m |
|---|---:|---:|---:|---:|
| Đường lên lều | 32 | **9,6** | **3,2** | **0,32** |
| Bờ dốc, $100\sqrt x$ | 31,6 | 17,3 | **10,0** | **3,2** |
| Bức tường, $100/x$ | 100 | 100 | 100 | 100 |
| Ngọn đồi, $10x^2$ | 20 | 20 | 20 | 20 |

Nhiều người tưởng bờ dốc là tệ nhất, vì ngay chỗ bắt đầu bờ đã dựng đứng. Nhưng dựng đứng thế không được lâu, và sợi dây 10 mét là đủ. (Độ cao chênh nhau *chưa đến* 10,0, vì hai người đứng cách nhau chưa đến 10 mét.) Trên bức tường, Oliver chọn hai chỗ $\frac1n$ và $\frac1{n+1}$. Với dây 100 mét cậu cần $n=3$, với dây 1 mét cần $n=32$, và lần nào cũng chênh 100 mét. Trên ngọn đồi, cậu chọn $n$ và $n+\frac1n$, lần nào cũng được hơn 20 mét một chút. Với sợi dây 1 mét, cậu phải đi ra tận kilômét 1001, nơi ngọn đồi cao 10 020 kilômét. Dây ngắn hơn thì cậu chỉ phải đi xa hơn thôi.

Hai con dốc đầu có đủ hai đầu mút, và với những con dốc như thế, định lý Heine và Cantor hứa rằng có dây dùng được. Về hai con dốc sau, định lý không nói gì, vì thiếu một đầu mút. Muốn biết thì phải đi tìm như Oliver. Một con dốc không có đầu mút thứ hai vẫn có thể có dây dùng được: xem câu đố 5.

### 2. Sợi dây chun bên cây thước

Bạn cần một sợi dây chun, một cái kéo, một cây bút và một cây thước 30 xentimét. Cắt sợi chun cho hở ra, đặt dọc theo thước, đừng kéo, rồi vạch lên chun từng xentimét, từ 10 đến 20. Giữ chun ở vạch 10 và vạch 20. Giờ kéo hai đầu ra: đầu trái từ 10 đến 7, đầu phải từ 20 đến 22. Các vạch giãn xa nhau ra. Có vạch nào vẫn nằm cạnh số cũ của mình không? Nếu có thì là vạch nào?

![Hình 1. Sợi chun lúc trước và lúc sau. Các vạch bên trái đã chạy sang trái, các vạch bên phải đã chạy sang phải. Có một vạch chẳng chạy đi đâu.](figs/02-vi.svg)

Đó là vạch 16. Chưa cần nhìn bạn cũng biết chắc là phải có một chỗ như thế. Vạch 10 đã chạy sang trái, vạch 20 đã chạy sang phải. Sợi chun còn liền một mạch, nên từ chỗ này sang chỗ kia, quãng chạy không nhảy bậc. Giữa sang trái và sang phải có một chỗ đứng yên. Đó vẫn là mẹo của sợi dây phơi, chỉ khác là lần này hai đầu dây đi ra ngoài.

Nếu sợi chun giãn đều thì còn tính được chỗ ấy ở đâu. Sợi chun trước dài 10 xentimét, giờ dài 15, vậy mỗi xentimét thành 1,5. Ta đo mọi thứ từ số 10 của thước, chỗ ban đầu của vạch bên trái. Vạch bên trái giờ nằm ở $-3$. Vạch trước ở $x$ thì giờ nằm ở $-3+1{,}5x$, vẫn đo từ số 10, và số này bằng $x$ chỉ khi $x=6$. Đó là số 16 trên thước. Hãy thử kéo kiểu khác. Lấy tay che cột cuối và đoán trước đã:

| Đầu trái kéo ra | Đầu phải kéo ra | Vạch đứng yên |
|---:|---:|---:|
| 4 cm | 4 cm | 15 |
| 3 cm | 2 cm | 16 |
| 2 cm | 3 cm | 14 |
| 1 cm | 4 cm | 12 |

Vạch đứng yên chia sợi chun theo đúng tỉ số của hai quãng kéo. Với 1 và 4 thì vạch ấy cách đầu trái một phần năm sợi chun. Nếu sợi chun của bạn có chỗ dày chỗ mỏng thì các số trên không còn đúng. Nhưng chỗ đứng yên thì vẫn có, có khi nằm giữa hai vạch bút. Chỉ khi sợi chun đứt thì không còn gì chắc chắn, vì lúc ấy chun không liền một mạch nữa.

### 3. Cái bàn cập kênh

Bạn cần một cái bàn vuông có bốn chân dài bằng nhau và một cái sàn lồi lõm nhè nhẹ, không có bậc. Bếp của căn lều có cả hai. Cái bàn cập kênh, và người ta thường gấp tờ khăn giấy nhét dưới một chân. Đừng lấy khăn giấy. Hãy xoay cái bàn thật chậm tại chỗ, nhiều nhất là một phần tư vòng, thỉnh thoảng ấn tay lên mặt bàn. Đến một góc nào đó, bàn đứng vững.

Vì sao phải có góc ấy? Gọi bốn chân, theo thứ tự đi vòng, là A, B, C, D, vậy A đối diện với C. Cộng độ cao của mặt sàn dưới A và dưới C, rồi trừ đi độ cao dưới B và dưới D. Gọi kết quả là $w$. Nếu $w=0$ thì hai tổng bằng nhau, và một nửa của chúng cũng bằng nhau. Một nửa tổng của A và C là độ cao của điểm chính giữa hai chỗ đặt chân A và C, với B và D cũng vậy. Vậy hai điểm chính giữa cao bằng nhau. Nhìn từ trên xuống, chúng lại cùng nằm ở tâm bàn. Thế thì chúng là một điểm. Hai đường thẳng cắt nhau cùng nằm trong một mặt phẳng: bốn chỗ đặt chân cùng nằm trong một mặt phẳng, và cả bốn chân đều đứng được. Nếu $w$ khác 0 thì ba chân đứng, chân thứ tư lơ lửng, và thế là cập kênh.

Giờ xoay bàn 90 độ. Khi đó A đứng vào chỗ cũ của B, B vào chỗ của C, cứ thế đi vòng: A và C chiếm chỗ của B và D. Phần trước được cộng thì nay bị trừ. Vậy $w$ đã đổi dấu, và nếu sàn không có bậc thì giữa đường có lúc $w$ bằng 0.

| Đã xoay | A và C cộng lại | B và D cộng lại | $w$ |
|---:|---:|---:|---:|
| 0° | 2 mm | 5 mm | −3 mm |
| 30° | 2 mm | 5 mm | −3 mm |
| 45° | 3 mm | 5 mm | −2 mm |
| 60° | 4 mm | 3 mm | 1 mm |
| 90° | 5 mm | 2 mm | 3 mm |

![Hình 2. Bên trái: bốn chân bàn nhìn từ trên xuống. Hình vuông màu cam là cái bàn khi đã xoay 30 độ. Bên phải: số $w$ trong bếp của căn lều. Ở khoảng 55 độ, số này bằng 0.](figs/03-vi.svg)

Trong lý lẽ này có một chỗ ăn gian nho nhỏ. Bàn đã nghiêng thì chân bàn không còn đứng đúng trên đường tròn ta vẽ. Sàn lồi lõm nhẹ thì chẳng ai nhận ra, nhưng một chứng minh thật sự phải lo cả chuyện đó. Năm 2005, bốn nhà toán học đã làm việc này trong bài báo "Mathematical table turning revisited". Và trước khi đặt nồi súp lên bàn, xin nhìn lại cho kỹ. Cái bàn không cập kênh nữa, nhưng mặt bàn có thể vẫn nghiêng.

## Câu đố

Mấy câu đầu dễ. Đến câu cuối thì nên kéo ghế lại, sau khi đã xoay bàn.

1. Alice nghĩ ra một số nguyên từ 1 đến 1000. Oliver được hỏi những câu như "Có lớn hơn 500 không?" Bao nhiêu câu thì chắc chắn đủ? Và phải chia đôi con đường 3200 mét bao nhiêu lần thì đoạn còn lại không dài quá một xentimét?
2. Chứng tỏ rằng $x^4=x+1$ có nghiệm giữa 1 và 2, rồi tìm nghiệm ấy, sai không quá một phần tư. Giữa hai số nguyên liên tiếp nào thì $2x^3-7x+30$ có nghiệm?
3. Hàm số nào dưới đây có giá trị lớn nhất, hàm số nào có giá trị nhỏ nhất? (a) $1-|x|$ từ $-2$ đến 1, có cả hai đầu mút. (b) $\frac1x$ từ 1 trở đi, không có điểm cuối. (c) $x$ trừ phần nguyên của nó, từ 0 đến 2, nên 1,7 cho ta 0,7. Nếu thiếu một giá trị, hãy nói xem định lý cần thêm điều gì.
4. Từ mười giờ đến mười hai giờ, một cabin cáp treo chạy lên chạy xuống dọc sườn núi, tùy ý, không nhảy bậc. Cabin có ít nhất một lần ở ga dưới cùng và ít nhất một lần ở ga trên cùng. Trong hai giờ đó, một con dê cũng đi lại tùy ý trên sườn núi, ngay dưới dây cáp. Chứng tỏ rằng có lúc cabin ở ngay trên đầu con dê.
5. Với $\dfrac{x}{1+x}$, xét mọi $x$ từ 0 trở đi, một sợi dây có đủ không? Với $\dfrac1{x^2}$, xét $x$ từ 0 đến 1, không kể 0, một sợi dây có đủ không?
6. Hàm ngược của $f(x)=\dfrac{x}{1+x}$ với $x\ge0$ là gì? Một người đọc được giá trị 0,9 và muốn biết chỗ. Người khác đọc được 0,99. Hai chỗ cách nhau bao xa? Từ đó nói được gì về một sợi dây chung cho hàm ngược?
7. Một con đường kéo dài mãi về cả hai phía và không nhảy bậc. Đường có thể đi qua mỗi độ cao đúng hai lần không? Còn đúng ba lần?

::: {.answers}
**Lời giải.**

1. Mười câu, vì $2^{10}=1024$ không nhỏ hơn 1000, còn chín câu chỉ phân biệt được $512$ số. Với con đường, cần $3200/2^n$ không quá $0{,}01$, tức là $2^n\ge320\,000$. Số $n$ đầu tiên như thế là $19$, vì $2^{18}=262\,144$ và $2^{19}=524\,288$.
2. Đặt $p(x)=x^4-x-1$ thì $p(1)=-1$, $p(1{,}5)\approx2{,}56$ và $p(1{,}25)\approx0{,}19$. Vậy nghiệm nằm giữa $1$ và $1{,}25$. Đa thức kia có giá trị $-3$ tại $-3$ và $28$ tại $-2$, vậy có nghiệm giữa $-3$ và $-2$.
3. (a) Lớn nhất là $1$ tại $0$, nhỏ nhất là $-1$ tại $-2$. (b) Lớn nhất là $1$ tại $1$. Không có giá trị nhỏ nhất, vì không có đầu mút thứ hai, và các giá trị chỉ tiến gần đến $0$. (c) Nhỏ nhất là $0$. Không có giá trị lớn nhất: các giá trị tiến gần đến $1$, nhưng đến $x=1$ và $x=2$ thì nhảy xuống $0$.
4. Lấy vị trí của cabin trừ vị trí của con dê, đo dọc theo sườn núi. Lúc cabin ở ga dưới cùng, hiệu này không lớn hơn $0$. Lúc cabin ở ga trên cùng, hiệu này không nhỏ hơn $0$. Hiệu không nhảy bậc, nên giữa hai lúc ấy có lúc bằng $0$.
5. Với hàm số đầu thì đủ. Hiệu của hai giá trị là $\dfrac{x-y}{(1+x)(1+y)}$, độ lớn không quá $|x-y|$. Vậy với sai số $\varepsilon$ thì dây $\varepsilon$ dùng được, dù không có đầu mút thứ hai. Với hàm số sau thì không. Tại $\frac1n$ và $\frac1{n+1}$, độ cao là $n^2$ và $(n+1)^2$. Chúng chênh nhau $2n+1$, trong khi hai chỗ sát lại gần nhau.
6. Từ $v=\frac{x}{1+x}$ suy ra $x=\frac{v}{1-v}$, với $v$ từ $0$ đến $1$, không kể $1$. Hai chỗ là $9$ và $99$, vậy cách nhau $90$, dù hai giá trị chỉ chênh nhau $0{,}09$. Giữa $0{,}99$ và $0{,}999$ còn tệ hơn. Không sợi dây nào dùng được cho hàm ngược, dù hàm số ban đầu có một sợi.
7. Hai lần thì không. Giả sử mỗi độ cao đều gặp đúng hai lần, và độ cao $v$ gặp tại $a$ và $b$. Giữa $a$ và $b$ con đường không có chỗ nào cao đúng $v$, nên nằm hẳn trên $v$ hoặc hẳn dưới $v$. Xét trường hợp nằm trên. (Trường hợp kia thì lật ngược hình lại.) Gọi $M$ là độ cao lớn nhất giữa $a$ và $b$, đạt được tại $c$. Trước $c$, đường lên từ $v$ đến $M$, sau $c$ đường xuống từ $M$ về $v$. Vậy mỗi độ cao giữa $v$ và $M$ đã gặp hai lần rồi. Nhưng $M$ cũng phải gặp lần thứ hai, tại một chỗ $d$. Nếu $d$ nằm ngoài, chẳng hạn bên phải $b$, thì từ $b$ đến $d$ đường phải lên từ $v$ đến $M$ thêm một lần. Thế là mỗi độ cao giữa $v$ và $M$ gặp lần thứ ba. Nếu $d$ nằm giữa $a$ và $b$ thì giữa $c$ và $d$ đường phải đi xuống rồi lại đi lên, nên những độ cao ngay dưới $M$ gặp bốn lần. Cả hai trường hợp đều trái với "đúng hai lần". Còn đúng ba lần thì được: lên 1, xuống 1, lên 1. Lúc này ta cao hơn lúc đầu 1. Từ đó lại làm như vậy, mãi mãi. Về phía bên trái thì làm y như thế theo chiều ngược lại.

![Hình 3. Câu đố 7. Bên trái: nếu gặp lại $M$ tại $d$ thì một độ cao thấp hơn $M$ một chút gặp ba lần. Bên phải: một con đường gặp mỗi độ cao đúng ba lần. Hai đường mảnh là độ cao 0,5 và độ cao 2.](figs/05-vi.svg)
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Con đường có gặp một độ cao nằm giữa độ cao hai đầu không? | Có, ít nhất một lần. Chia đôi thì tìm ra chỗ | Đường không được nhảy bậc, không được thiếu khúc nào |
| Hai thứ có lúc nào bằng nhau không? | Lấy hiệu, xem hiệu có đổi dấu không | Không đổi dấu chưa có nghĩa là "không" |
| Có chỗ cao nhất không? | Có, nếu đường đủ hai đầu mút. Các viên sỏi dồn đông ở đó | Thiếu một đầu mút thì có thể mất giá trị lớn nhất |
| Một sợi dây có dùng được cho mọi chỗ không? | Có, nếu đường đủ hai đầu mút | Dốc không gây hại. Thiếu đầu mút mới có thể gây hại |
| Có đọc ngược bảng được không? | Được, nếu không độ cao nào gặp hai lần. Khi đó chiều về không nhảy bậc | Đường phải liền một mạch |
| Tất cả các độ cao họp lại thành gì? | Một dải $[m,M]$ không có lỗ hổng | Các định lý nói "có", ít khi nói ở đâu |

::: {.verse}
**Quét lều**

| Chia đôi mãi cũng đến nơi,
| Một nghìn mét đúng như lời biển ghi.
| Người lên, kẻ xuống, cùng đi,
| Hai vầng trán đụng, sưng vì gặp nhau.
|
| Đỉnh hai, cờ một, tính sao?
| Cắt cờ làm nửa, cắm vào cả đôi.
| Thử dây, thử mãi rồi thôi,
| Một dây đủ cả, khỏi ngồi đắn đo.
|
| Súp bưng một chiếc nồi to,
| Nghìn thì ba chỗ, phải dò từng nơi.
| Bàn xoay đã vững đây rồi,
| Chỉ mong bát súp đừng trôi xuống sàn.
:::

## Cánh cửa tiếp theo

Chiều tối, mọi người xuống chỗ cây cầu. Bác Imsoll cõng cái nồi súp trên lưng, vì đến lượt bác rửa. Oliver thả một cái nút bần xuống sông, còn Alice đếm giây. Qua khỏi cầu, nước chảy mỗi lúc một nhanh. Sau 5 giây, nút bần cách cầu 2,5 mét, sau 10 giây 10 mét, sau 11 giây 12,1 mét.

"Đúng giây thứ mười thì nút bần trôi nhanh bao nhiêu?" Oliver hỏi. "Không phải tính trung bình đâu nhé. *Đúng lúc ấy* cơ."

Alice bắt đầu từ những gì đo được. Trong một giây tiếp theo, nút bần trôi 2,1 mét, vậy tốc độ trung bình là 2,1 mét trên giây. Trong một phần mười giây tiếp theo, nút bần trôi 0,201 mét, tức là 2,01 mét trên giây. Trong một phần trăm giây thì được 2,001.

| Thời gian tính từ giây thứ 10 | 1 s | 0,1 s | 0,01 s | 0 s |
|---|---:|---:|---:|---:|
| Quãng trôi | 2,1 m | 0,201 m | 0,02001 m | 0 m |
| Quãng trôi chia cho thời gian (m/s) | 2,1 | 2,01 | 2,001 | ? |

Cột cuối cùng mới là điều Oliver hỏi. Trong khoảng thời gian bằng không, nút bần không trôi được chút nào, mà 0 chia cho 0 thì ai cũng chịu. Lại đúng như sống núi thứ nhất: đường dẫn đến tận mép đá, còn hòn đá cuối cùng thì thiếu.

![Hình 4. Tốc độ trung bình của nút bần khi thời gian ngắn dần. Bên trái số 0 là khoảng thời gian ngay trước giây thứ 10, bên phải là ngay sau đó. Ở số 0 có một lỗ hổng.](figs/04-vi.svg)

Nhưng lần này không ai cắm cờ. Alice nhìn cái lỗ hổng thật lâu, từ bên trái, rồi từ bên phải. Các điểm ở cạnh đều như biết chỗ ấy phải là số nào. Có được phép đặt hòn đá trở lại không? Và số ấy có phải là tốc độ tại một khoảnh khắc mà dòng sông chẳng đi được chút nào?
