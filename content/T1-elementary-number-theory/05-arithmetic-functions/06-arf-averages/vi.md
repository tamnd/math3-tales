---
title: Trung bình mỗi ngày bao nhiêu ước
form: 2
quote: "Lúc đến đây tôi đầy ắp. Vậy mà chẳng ai hỏi xem sau trang 60 tôi thấy trong người thế nào."
by: "Một hộp mực tím"
---

Mực tím bán theo hộp, mỗi hộp đóng được năm trăm con dấu. Nắp hộp ghi như thế, bên cạnh hình một con bạch tuộc bị người ta bắt cười. Ông hàng mực đã đặt một hộp lên quầy và muốn biết bà trưởng phòng có lấy hộp thứ hai không. Ông bảo ông đợi được, đợi đến khi con ngựa của ông ăn xong chậu phong lữ.

Thế là có chừng mười phút. Bà trưởng phòng định viết lại một quyển sổ, dày một trăm trang. Ở trang $n$, mỗi ước của $n$ để lại một con dấu, cộng, trừ hoặc không gì cả. Trang 12 có các ước 1, 2, 3, 4, 6 và 12, nên tốn sáu con dấu. Một hộp có đủ cho cả trăm trang không?

![Hình 1. Trang 12 lấy đi sáu con dấu trong hộp, mỗi ước một con.](figs/01-vi.svg)

Oliver bắt đầu từ trang 1, ai mà chẳng làm thế. Một con dấu, hai, hai, ba, hai, bốn, hai, bốn, ba, bốn. Các số cứ lên lên xuống xuống như một cái cầu thang đóng vụng, và muốn cộng thêm số nào thì trước hết phải tìm hết ước của trang ấy. Đến trang 17 cậu có 52 con dấu, còn cằm cậu đã tì xuống tờ giấy kẻ ô. Đến trang 18 thì cậu ngủ.

## Hỏi các ước

Alice không đánh thức bạn. Cô bé lấy một quyển mỏng hơn, chỉ mười trang, và thử làm từ đầu bên kia. Oliver đã hỏi từng trang xem có mấy ước đến đó. Nhưng cũng có thể hỏi từng ước xem phải đến mấy trang.

| Ước | Những trang phải đến | Số con dấu |
|---:|:---|---:|
| 1 | tất cả | 10 |
| 2 | 2, 4, 6, 8, 10 | 5 |
| 3 | 3, 6, 9 | 3 |
| 4 | 4, 8 | 2 |
| 5 | 5, 10 | 2 |
| 6, 7, 8, 9, 10 | mỗi số chỉ đến trang của mình | 5 |

Tất cả là 27 con dấu. Mười trang đầu của Oliver, $1+2+2+3+2+4+2+4+3+4$, cũng là 27. Phải như vậy thôi. Vẫn là những con dấu ấy, chỉ có thứ tự nhìn là khác.

![Hình 2. Các con dấu của mười trang. Đếm theo hàng hay theo cột cũng được 27.](figs/02-vi.svg)

Với một trăm trang, số 1 cần 100 con dấu, số 2 cần 50. Số 3 đến các trang 3, 6, 9, cứ thế cho tới 99, vậy là 33. Chỉ việc lấy 100 chia cho ước rồi quên số dư đi. Việc quên ấy có hẳn một ký hiệu, là hai dấu ngoặc vuông bị cắt mất góc trên: $\lfloor100/3\rfloor=33$. Người ta gọi đó là **phần nguyên**. Nếu $D(x)$ là số con dấu cho $x$ trang thì

$$D(x)=\left\lfloor\frac x1\right\rfloor+\left\lfloor\frac x2\right\rfloor+\left\lfloor\frac x3\right\rfloor+\dots+\left\lfloor\frac xx\right\rfloor$$

Làm thế thì được lợi gì? Tìm các ước của một số thì mất công, còn chia cho 3 thì không. Máy tính cũng ghi quyển sổ của quầy thứ nhất theo cách này. Máy không hỏi từng số trong một triệu số xem có những ước nào. Máy cầm số 2, đi dọc dãy số, cứ hai số thì đánh một dấu bút chì. Rồi máy cầm số 3, cứ ba số lại đánh một dấu.

## Tờ giấy tự gập

Vẫn còn một trăm phép chia, mà phần lớn thì tẻ nhạt. Từ 51 trở đi, ước nào cũng chỉ đến đúng một lần. Alice xếp các con dấu của mỗi ước thành một chồng, rồi đặt các chồng cạnh nhau trên giấy kẻ ô, số 1 ngoài cùng bên trái. Trong chồng của số 3, từ dưới lên, các con dấu thuộc về trang 3, trang 6 và trang 9. Vậy con dấu ở cột 3, cao 2 ô, nằm ở trang $3\cdot2=6$. Nói chung, con dấu ở cột $d$, độ cao $e$, thuộc về trang $d\cdot e$.

![Hình 3. Vẫn 27 con dấu ấy, xếp thành chồng. Số ghi trên con dấu là trang, bằng cột nhân độ cao. Không trang nào quá 10, nên mọi con dấu nằm dưới đường cong mà trên đó cột nhân độ cao bằng 10.](figs/03-vi.svg)

Oliver thì đang ngủ trên tờ giấy lớn, tờ của một trăm trang. Mực chưa khô. Đúng lúc ấy cậu trở mình, kéo theo một góc giấy như người ta kéo chăn, và tờ giấy gập đôi từ góc này sang góc kia. Hình trên giấy in luôn sang nửa bên. Khi cậu tỉnh dậy và mở tờ giấy ra, không con dấu nào in nhầm vào ô trống.

"Hai bên giống hệt nhau," Oliver nói, và tưởng là mình vừa nằm mơ.

Nhưng cậu nói đúng. Con dấu ở cột 3, độ cao 2, thuộc trang 6. Ảnh soi gương của con dấu này nằm ở cột 2, độ cao 3, và cũng thuộc trang 6, vì $3\cdot2=2\cdot3$. Vậy chỗ nào có con dấu thì chỗ đối diện qua nếp gập cũng có. Thế thì chỉ cần đếm một bên, miễn là cẩn thận ở cái góc.

Với mười trang thì nhìn được hết. Ba chồng đầu có $10+5+3=18$ con dấu. Ba hàng dưới cùng là ảnh soi gương của ba chồng ấy, nên cũng có 18. Có sót con dấu nào không? Con dấu bị sót phải nằm từ cột 4 trở đi và cao từ 4 trở lên, tức là ở trang 16 hoặc xa hơn, mà quyển sổ hết ở trang 10. Nhưng ô vuông $3\cdot3$ con dấu ở góc vừa thuộc ba chồng, vừa thuộc ba hàng. Góc ấy đã được đếm hai lần, nên phải bớt đi 9:

$$2\cdot18-9=27$$

![Hình 4. Ba chồng và ba hàng. Ô vuông ở góc thuộc về cả hai.](figs/04-vi.svg)

Với một trăm trang thì góc là $10\cdot10$, vì $11\cdot11=121$ đã quá mất rồi. Mười chồng đầu tính xong rất nhanh:

$$100+50+33+25+20+16+14+12+11+10=291$$

Và $2\cdot291-100=482$. Một hộp là đủ, trong hộp còn lại 18 con dấu. Ông hàng mực nghe tin ấy mà vẫn giữ được nét mặt.

![Hình 5. Cả 482 con dấu của một trăm trang. Mười chồng, mười hàng, một góc một trăm.](figs/05-vi.svg)

Cách đếm này gọi là **phương pháp hyperbol**, vì đường cong phủ trên các con dấu là một đường hyperbol. Với một triệu trang, làm cách này chỉ cần một nghìn phép chia chứ không phải một triệu. Người thư ký quầy thứ nhất, ở nhà có con nhỏ, đem chuyện ấy đặt thành lời ru.

::: {.verse}
**Lời ru cậu bé ngồi đếm**

| Ngủ đi, cậu đếm làm chi,
|     Trang nào số Một cũng ghi một lần.
| Số Hai cách một trang gần,
|     Số Ba cách nữa, thưa dần thế thôi.
| Từ năm mươi mốt, than ôi,
|     Mỗi con dấu đứng lẻ loi một mình.
| Gập đôi tờ giấy vuông xinh,
|     Nửa này soi nửa kia, hình giống nhau.
:::

## Một trang trung bình

Đem 482 con dấu chia đều cho một trăm trang thì mỗi trang được 4,82. Chẳng trang nào có 4,82 con dấu, nhưng muốn mua mực thì đó đúng là con số cần biết. Đó là **số trung bình**.

Thế những quyển dày hơn thì sao? Bà trưởng phòng có vài quyển một nghìn trang. Lần nào Oliver cũng nhìn vào trang nhiều dấu nhất. Trong mười trang đầu, trang ấy có 4 con dấu, trong một trăm trang đầu có 12, trong một nghìn trang đầu có 32. Vậy là tăng gấp đôi, gấp ba, và cậu chờ đợi số trung bình cũng tăng như thế. Cậu đã định đặt mực cho nhiều năm.

| Số trang $x$ | Trang nhiều nhất | Tất cả con dấu $D(x)$ | Trung bình |
|---:|---:|---:|---:|
| 10 | 4 | 27 | 2,70 |
| 100 | 12 | 482 | 4,82 |
| 1000 | 32 | 7069 | 7,07 |
| 10 000 | 64 | 93 668 | 9,37 |
| 100 000 | 128 | 1 166 750 | 11,67 |
| 1 000 000 | 240 | 13 970 034 | 13,97 |

Số trung bình không tăng gấp đôi. Mỗi lần quyển sổ dày gấp mười, số ấy chỉ thêm khoảng 2,3, thế thôi. Trang nhiều dấu nhất là trang mà nhiều ước tình cờ gặp nhau, và trang ấy chỉ nói thay cho mình. Số trung bình thì hỏi cả những trang ít lời. Trong một trăm số đầu có 25 số nguyên tố, số nào cũng nhận hai con dấu rồi cảm ơn.

![Hình 6. Số con dấu trên các trang từ 1 đến 100, và số trung bình tính đến từng trang. Các cột nhảy lên nhảy xuống, còn đường kẻ gần như nằm yên.](figs/06-vi.svg)

## Con số 2,3 từ đâu ra

Lại hỏi các ước. Số 1 đem đến mỗi trang một con dấu. Số 2 thì hai trang mới có một, vậy trung bình mỗi trang nửa con dấu. Số 3 đem đến một phần ba con dấu. Cộng lại thì được

$$1+\frac12+\frac13+\frac14+\dots+\frac1x$$

Tổng này hơi quá, vì ta đã quên các số dư. Nhưng mỗi ước chỉ hụt đi chưa đến một con dấu. Có $x$ ước và $x$ trang, nên tính ra mỗi trang hụt chưa đến một con dấu. Với một trăm trang, tổng là 5,19, còn số trung bình thật là 4,82.

Một tổng như vậy lớn đến đâu? Alice vẽ các số thành những bậc thang, mỗi bậc rộng 1, rồi vẽ một đường cong chạy theo. Ở vị trí $t$, đường cong cao $1/t$. Rồi cô nhìn phần diện tích nằm dưới đường cong, trước hết là mảnh từ 1 đến 2. Hãy kéo mảnh ấy ra cho rộng gấp đôi, rồi ép xuống còn nửa chiều cao. Diện tích vẫn như cũ. Mà hình thu được đúng là mảnh từ 2 đến 4, vì ở chỗ xa gấp đôi thì đường cong thấp đi một nửa. Từ 4 đến 8 cũng thế, và cứ thế mãi.

![Hình 7. Ba mảnh dưới đường cong. Mảnh sau rộng gấp đôi và thấp bằng nửa mảnh trước. Cả ba có cùng diện tích, khoảng 0,69.](figs/07-vi.svg)

Vậy mỗi lần quyển sổ dày gấp đôi, diện tích thêm vào vẫn là chừng ấy, khoảng 0,69. Mỗi lần dày gấp mười, diện tích thêm vào luôn bằng mảnh từ 1 đến 10, tức là 2,30. Con số ấy ở đây chứ đâu.

Diện tích dưới đường cong từ 1 đến $x$ là **lôgarit tự nhiên** của $x$, viết là $\log x$. Ta đã gặp lôgarit ở quầy thứ sáu, là thước đo biến phép nhân thành phép cộng, và bây giờ thì nhìn thấy tận mắt. Nhân số trang với mười, thì cộng thêm 2,30.

Còn phải so các bậc thang với đường cong. Bậc đầu tiên có diện tích 1. Các bậc sau đều nằm gọn dưới đường cong, nên tổng không quá $1+\log x$. Còn nếu dời mỗi bậc sang phải một đoạn bằng bề rộng của bậc thì các bậc nhô lên khỏi đường cong, nên tổng lớn hơn $\log x$.

![Hình 8. Bên trái: từ bậc thứ hai trở đi, các bậc nằm gọn dưới đường cong. Bên phải: dời đi một ô, các bậc che kín đường cong.](figs/08-vi.svg)

Tổng hơn $\log x$ nhiều nhất là 1, còn số trung bình thật thì kém tổng chưa đến 1. Vậy số ước trung bình của các số từ 1 đến $x$ chênh với $\log x$ nhiều nhất là 1, với mọi $x$. Với một triệu, lôgarit là 13,82, số trung bình là 13,97. Cũng vì thế mà chiếc máy tính cầm bút chì làm nhanh đến vậy: với một triệu số, tính ra mỗi số chỉ tốn chừng 14 dấu.

Nhờ tờ giấy gập đôi, ta tìm được $D(x)$ chính xác hơn nhiều, vì chỉ còn ít chồng bị hụt số dư. Chính xác được đến đâu thì đến nay chưa ai biết. Chuyện ấy kể tiếp ở cuối bài.

## Gộp mọi ngọn đèn

Người thư ký quầy thứ ba nghe từ nãy, giờ cũng muốn biết cho những ngọn đèn của mình. Với các vị khách từ 1 đến 10, số đèn của các số lạ là $1,1,2,2,4,2,6,4,6,4$, cộng lại là 32. Chuyện này có hình vẽ nào không?

Alice lấy một ô vuông mười nhân mười. Ở cột $n$, cô chấm một chấm tại mỗi độ cao $k$ mà $k$ không có ước chung nào với $n$ ngoài số 1. Mỗi chấm là một cặp số lạ nhau. Ở nửa dưới, tính đến đường chéo, cột $n$ có đúng những ngọn đèn của $n$, nên nửa này có 32 chấm. Nửa trên là ảnh soi gương, vì 3 lạ với 8 thì 8 cũng lạ với 3. Trên chính đường chéo chỉ có cặp 1 và 1. Cặp ấy đã được đếm hai lần, nên trong một trăm ô có $2\cdot32-1=63$ chấm.

![Hình 9. Các cặp số lạ nhau, tính đến 40. Có 979 chấm trong 1600 ô.](figs/09-vi.svg)

Với cạnh 10, đó là 63 phần trăm. Với cạnh 40 là 61,2, với cạnh 100 là 60,9. Trông như con số này muốn dừng chân ở đâu đó.

## Con đường đã đi

![Hình 10. Từ một hộp mực đến mọi cặp số lạ nhau.](figs/10-vi.svg)

Bà trưởng phòng mua đúng một hộp. Ông hàng mực viết hóa đơn, gỡ bông phong lữ cuối cùng ra khỏi miệng ngựa và trả lại bà, kể ra cũng tử tế. Đến cửa thì ông ngoái lại. Sổ một trăm trang thì được rồi, ông bảo, nhưng ông có thấy hàng khách đứng ngoài kia. Mỗi ngày thêm một số, mà chẳng có số nào là số cuối. Nếu cứ thế không bao giờ dừng thì sao?

## Bí mật toán học

> **Định nghĩa.** $D(x)=\sum_{n\le x}\tau(n)$ và $\Phi(x)=\sum_{n\le x}\varphi(n)$.
>
> **Đổi thứ tự.** $D(x)=\sum_{d\le x}\left\lfloor\frac xd\right\rfloor$ là số cặp $(d,e)$ các số nguyên dương thỏa mãn $de\le x$.
>
> **Phương pháp hyperbol.** Với $s=\lfloor\sqrt x\rfloor$, $\ D(x)=2\sum_{d\le s}\left\lfloor\frac xd\right\rfloor-s^2$.
>
> **Định lý.** Với $x\ge1$,
>
> $$\log x<\sum_{n\le x}\frac1n\le1+\log x,$$
>
> $$x\log x-x<D(x)\le x\log x+x.$$
>
> **Các cặp.** Trong $N^2$ cặp $(a,b)$ với $1\le a,b\le N$, có đúng $2\,\Phi(N)-1$ cặp số nguyên tố cùng nhau.

Cách đọc: $\sum_{n\le x}$ là cộng qua mọi số nguyên từ 1 đến $x$. Phần nguyên $\lfloor y\rfloor$ là số nguyên lớn nhất không vượt quá $y$. Chữ $\Phi$ là chữ phi hoa của Hy Lạp, dùng cho tổng của các phi nhỏ. Trong phương pháp hyperbol, cặp nào cũng có $d\le s$ hoặc $e\le s$, vì nếu không thì $de\ge(s+1)^2>x$. Hình vuông gồm các cặp có cả hai số không quá $s$ đã được đếm hai lần. Định lý đúng với mọi $x$, vì lý lẽ về diện tích không dùng đến con số cụ thể nào. Trong sách ở trường, lôgarit tự nhiên thường được viết là $\ln x$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đổi thứ tự | Hỏi các ước, đừng hỏi các trang | Cộng mà không phải tìm ước |
| $\lfloor x/d\rfloor$ | Cứ ba trang có một số 3 | Đếm các bội của $d$ |
| Phương pháp hyperbol | Tờ giấy gập đôi lúc ngủ mơ | Một nghìn bước cho một triệu |
| Trung bình gần $\log x$ | Ba mảnh cùng diện tích | Thấy số ấy tăng chậm thế nào |
| $2\,\Phi(N)-1$ | Nửa ô vuông đầy chấm | Đếm các cặp số lạ nhau |

## Thử nghĩ xem

1. Một quyển sổ 20 trang cần bao nhiêu con dấu? Hãy gập tờ giấy lại.
2. Một quyển sổ dày lên một nghìn lần, từ 1000 trang thành một triệu trang. Số trung bình tăng thêm bao nhiêu? Hãy so với bảng.
3. Trên tờ giấy của một trăm trang, có bao nhiêu con dấu nằm đúng trên nếp gập, và thuộc những trang nào?

::: {.answers}
**Lời giải.** 1. Góc là $4\cdot4$, vì $5\cdot5=25$ đã quá. $20+10+6+5=41$, và $2\cdot41-16=66$. 2. Khoảng $\log1000=6{,}91$, cũng bằng khi đi từ 1 đến 1000. Trong bảng, số ấy đi từ 7,07 đến 13,97, tức là thêm 6,90. 3. Mười con dấu. Trên nếp gập, cột bằng độ cao, nên đó là các trang $1,4,9,16$, cứ thế cho đến 100. Cũng vì vậy mà chỉ các số chính phương mới có một số lẻ các ước: mọi con dấu khác đều có bạn ở phía bên kia.
:::

## Ghi chú lịch sử

**Tiền tiêu vặt.** Peter Gustav Lejeune Dirichlet là con trai ông trưởng trạm bưu điện ở Düren. Chưa đầy mười hai tuổi, cậu đã lấy tiền tiêu vặt đi mua sách toán. Năm 1849 ông gập tờ giấy lại, và nhờ thế tính được tổng số các ước với sai số tăng không nhanh hơn $\sqrt x$. Thế nào là một tổng quá dài thì ông biết rõ. Năm 1853 ông viết thư than với người học trò cũ là Kronecker rằng mỗi tuần ông phải giảng mười ba buổi, chưa kể các việc khác. Hai năm sau người ta mời ông giữ ghế giáo sư của Gauss ở Göttingen, và ở đó yên tĩnh hơn. Đếm một nửa mà được cả tổng, với một người đang mệt thì đó là ý hay.

*Nguồn: MacTutor History of Mathematics, J. J. O'Connor và E. F. Robertson, "Johann Peter Gustav Lejeune Dirichlet"; MathWorld, E. W. Weisstein, "Dirichlet Divisor Problem".*

**Cuộc đua đi xuống.** Suốt một trăm bảy mươi năm, người ta tìm cách làm cho sai số nhỏ hơn $\sqrt x=x^{1/2}$. Voronoi xuống được số mũ $1/3$ năm 1903, Huxley xuống được $131/416$ năm 2003, tức khoảng 0,3149, và từ đó đến nay chưa ai xuống thấp hơn được bao nhiêu. Năm 1916, Hardy và Landau chứng tỏ rằng không thể xuống dưới $1/4$. Số mũ tốt nhất là bao nhiêu thì đến năm 2026 chưa ai biết. Vậy là những con dấu trên giấy kẻ ô, trẻ con cũng đếm được, lại dẫn tới một câu hỏi còn bỏ ngỏ.

*Nguồn: MathWorld, E. W. Weisstein, "Dirichlet Divisor Problem".*
