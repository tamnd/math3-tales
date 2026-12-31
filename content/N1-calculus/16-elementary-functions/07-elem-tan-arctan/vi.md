---
title: Một, trừ một phần ba, cộng một phần năm
form: 2
quote: "Sáng nay tôi còn nguyên vẹn. Xin đừng hỏi thêm."
by: "Một đồng xu, sau lần trả thứ ba"
---

"Bốn đồng," Oliver nói và đặt tiền lên bàn.

Cậu nợ bác thợ ống nước đúng $\pi$ đồng xu tiền xà phòng, và đêm qua cậu ngủ không ngon. Bốn đồng thì thừa, chính cậu cũng biết. Bác thợ bèn trả lại một phần ba của bốn đồng, muốn thế phải cưa một đồng xu. Bây giờ bác có 2,6667 đồng, lại thiếu. Oliver trả thêm một phần năm của bốn đồng. Bác trả lại một phần bảy.

$$
4-\frac43+\frac45-\frac47+\frac49-\cdots
$$

Cả buổi tối cứ như thế. Cậu đưa, bác trả lại, cái cưa kêu ken két, và đống mạt đồng trên bàn cao dần. Đến lần thứ 30 thì hai người nghỉ tay. Hai dòng cuối của bảng là tính bằng bút chì.

| Số lần trả | Lần cuối cùng | Bác thợ có |
|---:|---:|---:|
| 1 | 4 | 4 |
| 2 | trả lại 1,3333 | 2,6667 |
| 3 | 0,8 | 3,4667 |
| 4 | trả lại 0,5714 | 2,8952 |
| 5 | 0,4444 | 3,3397 |
| 10 | trả lại 0,2105 | 3,0418 |
| 100 | trả lại 0,0201 | 3,1316 |
| 1000 | trả lại 0,0020 | 3,1406 |

![Hình 1. Số tiền bác thợ có sau mỗi lần trả. Lúc thừa lúc thiếu, và đường nằm giữa là π.](figs/01-vi.svg)

Cách trả này là do giáo sư bày cho Oliver. Giáo sư viết lên một tờ giấy ăn rồi đi ngủ. *Một phần tư của $\pi$ là một, trừ một phần ba, cộng một phần năm, trừ một phần bảy, cứ thế mãi.* Nhìn con số thì có vẻ giáo sư đúng. Nhưng các số lẻ thì dính dáng gì đến lúc nước bể 3 xuống đến vạch?

## Sợi dây căng qua bánh xà phòng

"Trước khi cưa thêm đồng nào, tôi muốn xem đường ống đã," bác thợ nói. Bác buộc một sợi dây vào lỗ thoát nước giữa hồ, căng dây qua bánh xà phòng đến một cái cọc dài. Cọc thật thì nằm trên mặt nước, nhưng trên bản vẽ của bác thì cọc dựng thẳng đứng, cách lỗ thoát nước đúng một mét về bên phải. Ta cứ nói cao thấp, lên xuống như trên bản vẽ. Xà phòng bơi thì dây xoay, và chỗ dây chạm cọc leo dần lên.

Ta gọi chỗ ấy là điểm chạm. Ở phút $x$ thì điểm chạm cao bao nhiêu? Xà phòng ở bên phải $\cos x$ và ở trên $\sin x$. Giả sử xà phòng ở bên phải 0,8 và ở trên 0,6. Kéo dài dây ra tới cọc, bề ngang từ 0,8 thành 1, tức là chia cho 0,8, và bề cao cũng thế, thành $0{,}6:0{,}8=0{,}75$. Lúc nào cũng vậy, chiều cao là $\sin x$ chia cho $\cos x$. Chiều cao này gọi là **tang** của $x$:

$$
\tan x=\frac{\sin x}{\cos x}.
$$

![Hình 2. Sợi dây từ lỗ thoát nước qua bánh xà phòng đến cái cọc. Điểm chạm trên cọc cao tan x.](figs/02-vi.svg)

Ở phút 0, điểm chạm ở độ cao 0. Ở phút 1 là 1,557, ở phút 1,5 đã là 14,1, và ngay trước phút $\frac\pi2$, khi xà phòng gần như ở thẳng phía trên, thì điểm chạm đã ra ngoài nhà tắm từ lâu. Đúng lúc $\frac\pi2$ thì không có chiều cao nào, vì $\cos\frac\pi2=0$.

Có một lúc đáng chú ý, đó là phút $\frac\pi4$. Quy tắc phần tư vòng là $\sin\left(x+\frac\pi2\right)=\cos x$. Đặt $x=-\frac\pi4$ thì được $\sin\frac\pi4=\cos\left(-\frac\pi4\right)$. Cosin chỉ có lũy thừa chẵn, nên số này là $\cos\frac\pi4$. Vậy lúc ấy hai bể cao bằng nhau, và điểm chạm ở độ cao 1. *Điểm chạm cần $\frac\pi4$ phút để leo mét đầu tiên.* Nếu tính được thời gian này bằng một cách khác thì ta biết $\frac\pi4$.

Điểm chạm leo nhanh đến đâu? Theo quy tắc thương ở Chương 7, và vì $\cos^2x+\sin^2x=1$,

$$
\tan' x=\frac{\cos x\cos x+\sin x\sin x}{\cos^2x}=1+\tan^2x .
$$

Ở độ cao $y$, điểm chạm leo với tốc độ $1+y^2$ mét mỗi phút. Dưới chân cọc là 1, ở độ cao 1 là 2, ở độ cao 3 là 10.

## Thời gian cho một mét

Hãy lật ngược câu hỏi, như đã làm với vòi thứ nhất. Đến phút nào thì điểm chạm ở độ cao $y$? Hàm số này gọi là **arctang**, viết là $\arctan y$. Vậy $\arctan1=\frac\pi4$.

Ai chạy $1+y^2$ mét mỗi phút thì ở chỗ ấy cần $\frac1{1+y^2}$ phút cho một mét. Đó là quy tắc đạo hàm của hàm ngược, từ Chương 7:

$$
\arctan' y=\frac1{1+y^2}.
$$

Mà đã biết mỗi khúc cọc nhỏ tốn bao nhiêu thời gian thì thời gian cho mét đầu tiên là tổng của các khúc, tức là một diện tích (Chương 11):

$$
\frac\pi4=\int_0^1\frac{1}{1+t^2}\,dt .
$$

Ở cánh cửa có hai dòng chữ, trong truyện thứ hai, thời gian cũng là một diện tích. Lần đó là diện tích dưới $\frac1t$, lần này là diện tích dưới $\frac1{1+t^2}$.

![Hình 3. Thời gian cho mét đầu tiên là một diện tích. Dưới chân cọc, mỗi mét tốn một phút, còn ở độ cao 1 chỉ tốn nửa phút.](figs/03-vi.svg)

## Các số lẻ từ đâu ra

Giờ phải tính diện tích ấy. Diện tích dưới $1$, $t^2$, $t^4$, $t^6$ từ 0 đến 1 thì ta biết từ Chương 11: $1$, $\frac13$, $\frac15$, $\frac17$. Các số lẻ đây rồi. Chỉ còn phải ghép $\frac1{1+t^2}$ từ những lũy thừa như thế. Đem $1-t^2+t^4$ nhân với $1+t^2$. Gần như mọi thứ triệt tiêu, còn lại $1+t^6$. Vậy

$$
\frac1{1+t^2}=1-t^2+t^4-\frac{t^6}{1+t^2}.
$$

Đẳng thức này đúng tuyệt đối: một tổng hữu hạn, kèm một phần dư ở cuối. Bây giờ lấy diện tích. Phần dư không bao giờ lớn hơn $t^6$, nên diện tích của phần ấy nhiều nhất là $\frac17$:

$$
\frac\pi4=1-\frac13+\frac15-\text{(nhiều nhất }\tfrac17).
$$

![Hình 4. Đường cong và các tổng 1; 1 trừ t²; 1 trừ t² cộng t⁴. Các tổng nằm trên rồi nằm dưới, luân phiên nhau.](figs/04-vi.svg)

Lấy thêm lũy thừa thì cũng như vậy. Sau $n$ số hạng, phần dư nhiều nhất là $\frac1{2n+1}$. Số này dần về 0, nên chuỗi vô hạn là đúng. Người ta gọi đó là chuỗi Leibniz:

$$
\frac\pi4=1-\frac13+\frac15-\frac17+\cdots
$$

Sao lại phải nhọc công với phần dư, không viết luôn một chuỗi lũy thừa vô hạn ngay từ đầu? Vì tại $t=1$ thì chuỗi ấy là $1-1+1-1+\cdots$, và chuỗi này không có tổng. Còn tổng hữu hạn kèm phần dư thì đúng với mọi $t$ từ 0 đến 1, kể cả tại $t=1$.

::: {.verse}
**Một buổi tối**

| Trả thừa, bác lại đưa về,
| Đưa rồi lại thiếu, cậu kê thêm vào.
| Cưa xu ken két ồn ào,
| Mạt đồng trên mặt bàn cao từng giờ.
|
| Cậu ngồi ngáp, hỏi lơ mơ:
| "Bao giờ mới hết, bác chờ được không?"
| Bác nhìn mấy mảnh xu đồng:
| "Lần nào cũng sát, mà trông còn dài."
:::

## Những đồng xu nhỏ hơn

Tổng thì đúng, mà trả nợ kiểu ấy thì dở. Sau $n$ lần trả vẫn còn sai chừng $\frac1n$. Muốn đúng hai chữ số sau dấu phẩy thì cần khoảng một trăm lần, ba chữ số thì một nghìn, sáu chữ số thì một triệu. Mỗi phút trả một lần thì phải cưa gần hai năm.

Chậm là vì mét đầu tiên quá dài. Với một độ cao $x$ ở giữa 0 và 1, cũng cách tính ấy cho

$$
\arctan x=x-\frac{x^3}{3}+\frac{x^5}{5}-\frac{x^7}{7}+\cdots
$$

Tại $x=1$, các lũy thừa chẳng giúp được gì. Tại $x=\frac12$ thì mỗi lũy thừa chỉ còn một phần tư của lũy thừa trước. Vì vậy bác thợ đòi những độ cao nhỏ hơn. Có thể ghép thời gian cho một mét từ thời gian của những độ cao nhỏ không?

Giả sử sau $x$ phút điểm chạm ở độ cao $a$, sau $y$ phút thì ở độ cao $b$. Vậy sau $x+y$ phút thì ở đâu? Ta đã có công thức cộng từ truyện bánh xà phòng. Lấy công thức của sin chia cho công thức của cosin, rồi chia cả tử lẫn mẫu cho $\cos x\cos y$:

$$
\tan(x+y)=\frac{\sin x\cos y+\cos x\sin y}{\cos x\cos y-\sin x\sin y}=\frac{\tan x+\tan y}{1-\tan x\tan y}=\frac{a+b}{1-ab}.
$$

Bác thợ muốn kết quả là 1. Lấy $a=\frac12$ thì $\frac12+b$ phải bằng $1-\frac b2$, từ đó ra $b=\frac13$. Thử lại: tử số là $\frac56$, mẫu số là $1-\frac16=\frac56$. Vậy hai khoảng thời gian gộp lại là $\frac\pi4$:

$$
\arctan\frac12+\arctan\frac13=\frac\pi4 .
$$

John Machin còn tìm được cách hay hơn, với $\frac15$ và số tí hon $\frac1{239}$. Ta dùng luôn, còn bạn có thể kiểm tra ở phần bài tập:

$$
\frac\pi4=4\arctan\frac15-\arctan\frac1{239}.
$$

| Số hạng của mỗi tổng | Đi cả mét một lần | Với $\frac12$ và $\frac13$ | Với $\frac15$ và $\frac1{239}$ |
|---:|---:|---:|---:|
| 1 | 4 | 3,333 | 3,1832636 |
| 2 | 2,667 | 3,117 | 3,1405970 |
| 3 | 3,467 | 3,146 | 3,1416210 |
| 4 | 2,895 | 3,1409 | 3,1415918 |
| 6 | 2,976 | 3,1416 | 3,1415927 |

Cả ba cột đều đi về cùng một số, nhưng nhanh chậm khác nhau. Muốn sai số dưới một phần triệu thì cột đầu cần khoảng một triệu số hạng, cột cuối chỉ cần bốn.

![Hình 5. Sai số sau mỗi số hạng, trên thang mà mỗi vạch bằng một phần trăm vạch ở trên. Cả ba cách đều đi đến π, cách dùng 1/5 và 1/239 nhanh nhất.](figs/05-vi.svg)

Thế là Oliver lấy tiền về, trả lại từ đầu theo cách của Machin. Sau sáu lượt, chỗ chênh lệch còn nhỏ hơn một hạt mạt đồng trên bàn. Nhưng bác thợ chưa gạch món nợ trong sổ. Cầm cưa mà trả thì có ai trả được đúng $\pi$ đồng hay không, bác chưa biết, nên bác ghi một dấu hỏi bên cạnh.

## Con đường đã đi

![Hình 6. Sợi dây cho ta một khoảng thời gian và một diện tích. Từ đó một đường dẫn đến tổng chậm, một đường dẫn đến các tổng nhanh.](figs/06-vi.svg)

Rồi bác thợ cất cưa, dẫn hai bạn ra xem bức tường dài bên hông. Trên cao, bên trái có một cái móc, bên phải có một cái nữa. Bác đã vẽ sẵn lên lớp vữa một đường cong nối hai cái móc. Ngày mai sẽ có một sợi xích đến, và xích phải treo đúng theo đường ấy. Oliver nhận ra đường cong ngay. Parabol đấy, cậu nói, cái gì ném đi hay treo lên thì cũng là parabol hết. Sợi xích có đồng ý với cậu không?

## Bí mật toán học

> **Định nghĩa.** $\tan x=\frac{\sin x}{\cos x}$ với mỗi $x$ có $\cos x\ne0$. Với mỗi số thực $y$, $\arctan y$ là số $x$ duy nhất ở giữa $-\frac\pi2$ và $\frac\pi2$ sao cho $\tan x=y$.
>
> **Đạo hàm.** $\tan'=1+\tan^2$ và $\arctan' y=\frac1{1+y^2}$.
>
> **Chuỗi Leibniz.** Với $S_n=1-\frac13+\frac15-\cdots\pm\frac1{2n-1}$:
>
> $$
> \left|\frac\pi4-S_n\right|\le\frac1{2n+1}.
> $$
>
> Với $-1\le x\le1$: $\displaystyle\arctan x=\sum_{k=0}^\infty\frac{(-1)^kx^{2k+1}}{2k+1}$.

Cách đọc các ký hiệu: tan đọc là "tang", arctan đọc là "ác tang", nghĩa là cung ứng với tang ấy. Dấu $\pm$ ở đây là cộng khi $n$ lẻ, là trừ khi $n$ chẵn.

Vì sao mỗi độ cao ứng với đúng một $x$? Ở giữa $-\frac\pi2$ và $\frac\pi2$, đạo hàm $1+\tan^2x$ luôn dương, nên điểm chạm leo suốt. Về phía đầu bên phải, điểm chạm vượt mọi độ cao, còn về phía đầu bên trái thì xuống thấp hơn mọi độ cao. Ở giữa, theo định lý ở Chương 6, không độ cao nào bị bỏ sót.

Phần dư trong trường hợp chung: $\frac1{1+t^2}=1-t^2+\cdots\pm t^{2n-2}\mp\frac{t^{2n}}{1+t^2}$, và diện tích của mảnh cuối cùng từ 0 đến 1 nằm giữa 0 và $\int_0^1t^{2n}\,dt=\frac1{2n+1}$.

Trong công thức cho $\tan(x+y)$, cả ba cosin, của $x$, của $y$ và của $x+y$, đều phải khác 0. Với $\frac12$ và $\frac13$ thì cả hai khoảng thời gian đều nhỏ hơn $\frac\pi4$, nên tổng của chúng nhỏ hơn $\frac\pi2$, và ở đó độ cao 1 chỉ ứng với $\frac\pi4$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\tan x=\frac{\sin x}{\cos x}$ | Điểm chạm trên cọc | Đường qua lỗ thoát nước dốc bao nhiêu |
| $\tan'=1+\tan^2$ | Càng cao càng nhanh | Lối đi đến diện tích |
| $\arctan1=\frac\pi4$ | Thời gian cho mét đầu tiên | $\pi$ mà không cần sin |
| Tổng hữu hạn kèm phần dư | Sau ba số hạng, dư nhiều nhất $\frac17$ | Biết chắc sai số |
| $1-\frac13+\frac15-\cdots$ | Một buổi tối cưa xu | Đúng nhưng chậm |
| $\frac12$ và $\frac13$ | Những đồng xu nhỏ hơn | Vẫn số ấy, mà nhanh |

## Thử nghĩ xem

1. Ước lượng $\arctan\frac12$ bằng ba số hạng. Sai số có thể lớn bao nhiêu?
2. Sau bao nhiêu lần trả thì Oliver chắc chắn còn cách $\pi$ chưa đến 0,001 đồng? Hãy dùng $\frac4{2n+1}$.
3. Kiểm tra công thức Machin: dùng công thức cộng của tang để ghép $\frac15$ với $\frac15$, ghép kết quả với chính nó, rồi bớt đi $\frac1{239}$.

::: {.answers}
**Lời giải.** 1. $\frac12-\frac1{24}+\frac1{160}=0{,}46458$. Số hạng tiếp theo là $\frac1{7\cdot128}$, khoảng 0,0011, và sai số không lớn hơn số ấy. (Giá trị đúng là 0,46365.) 2. $\frac4{2n+1}<0{,}001$ khi $2n+1>4000$, vậy từ $n=2000$ trở đi thì chắc chắn. Thật ra chừng 1000 lần trả là đủ, vì chặn này lớn gấp đôi sai số thật. 3. $\frac{2/5}{1-1/25}=\frac5{12}$. Rồi $\frac{10/12}{1-25/144}=\frac{120}{119}$. Để bớt đi thì lấy $b=-\frac1{239}$. Tử số là $\frac{120}{119}-\frac1{239}=\frac{28561}{28441}$, mẫu số là $1+\frac{120}{119\cdot239}=\frac{28561}{28441}$. Vậy độ cao là 1.
:::

## Ghi chú lịch sử

**707 chữ số.** Năm 1706, William Jones viết rằng $\pi$ đã được tính đến hơn 100 chữ số "nhờ ngòi bút chính xác và mau lẹ của ông John Machin tài trí". William Shanks dùng cùng công thức ấy và đi xa hơn nhiều. Suốt nhiều ngày dài, buổi sáng ông tính thêm chữ số mới, buổi chiều ông kiểm tra lại. Năm 1873, ông công bố 707 chữ số. Vào những năm 1940, D. F. Ferguson tính lại $\pi$ bằng một công thức khác, và từ chữ số thứ 528 trở đi thì kết quả không khớp. Ông tìm ra rằng Shanks đã bỏ sót hai số hạng. Trong 707 chữ số ấy, 527 chữ số là đúng.

*Nguồn: J. J. O'Connor và E. F. Robertson, "John Machin", "William Shanks" và "A history of Pi", MacTutor History of Mathematics, Đại học St Andrews.*
