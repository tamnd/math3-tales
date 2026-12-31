---
title: Cách mức giữa bao xa
form: 2
quote: "Cái ao trung bình sâu ba mươi phân. Làm ơn gửi cho một chiếc thuyền."
by: "Một cô gà mái cả tin"
---

Hai hòn đảo gửi thư đến trạm thời tiết cùng một ngày, và đảo nào cũng kèm theo số trung bình của mình. Đảo Pell trung bình mỗi ngày mưa hai mi-li-mét. Đảo Dray mỗi ngày trung bình mưa hai mi-li-mét. Cả hai cùng hỏi nên mặc gì.

Bác giữ trạm lấy hai tấm thiệp và viết lên mỗi tấm "áo khoác mỏng". Có hai hòn đảo giống nhau thì đỡ tốn mực. Bác đang tìm tem thì cửa mở, bác đưa thư của đảo Dray bước vào, mặc quần bơi, đội mũ bưu tá, túi thư bọc trong tấm vải dầu.

"Ở Dray chẳng ai cần áo khoác đâu," bác ấy nói, vừa chăm chú đọc tấm thiệp vừa nhỏ nước xuống đó. "Mười ngày thì chín ngày không một giọt. Ngày thứ mười trời trút xuống một thể, hai mươi mi-li-mét. Mà phố nào ở Dray cũng dốc về phía nhà bưu điện. Nên hôm ấy cả đảo nằm trên giường, còn tôi thì bơi."

Thế mà trung bình là hai ư? Mười ngày mang đến $9\cdot0+1\cdot20=20$ mi-li-mét, chia ra mỗi ngày $2$. Bức thư không hề nói dối. Còn ở Pell, như lá thư sau đó giải thích, ngày nào cũng mưa: $1$ mi-li-mét hoặc $3$, hai mức hay gặp như nhau. Mỗi ngày cũng $2$, và ở đó thì áo khoác mỏng là vừa khéo.

![Hình 1. Pell và Dray trên hai thanh đòn. Cả hai cùng nằm ngang khi đỡ ở 2, mà các khối nặng thì đặt khác nhau đến thế.](figs/01-vi.svg)

::: {.verse}
**Bác đưa thư đảo Dray**

| Chín ngày đảo nắng chang chang,
| Bụi bay mặt phố, mèo vàng ngủ trưa.
| Hôm sau bỗng trút cơn mưa,
| Thư bơi cùng bác, phố vừa thành sông.
| Trung bình chỉ một vũng nông
| Vừa cho chim sẻ đứng trong rửa mình.
| Bác cười, gấp giấy làm thinh:
| Mười ngày một bận, một mình bác bơi.
:::

Đáng lẽ trong thư còn phải có thêm con số nào nữa?

## Dấu trừ ăn mất dấu cộng

Đáng lẽ hai bức thư phải cho biết các ngày nằm cách mức giữa bao xa. Alice ghi ra **độ lệch** của từng ngày: giá trị của ngày ấy trừ đi trung bình. Ở Pell độ lệch là $-1$ hoặc $+1$, ở Dray là $-2$ hoặc $+18$. Rồi cô bé lấy trung bình của các độ lệch, và đảo nào cũng ra số $0$.

$$-2\cdot0{,}9+18\cdot0{,}1=0$$

Lúc nào cũng thế. Trung bình là chỗ mà thanh đòn nằm ngang, nên bên trái kéo mạnh bao nhiêu thì bên phải kéo mạnh bấy nhiêu. Trừ với cộng ăn hết của nhau.

Vậy phải bỏ dấu trừ đi. Bình phương thì không có dấu trừ: $(-2)\cdot(-2)=4$. Hãy bình phương các độ lệch, *rồi mới* lấy trung bình. Đó là **phương sai**. Chữ "sai" ở đây nghĩa là chênh lệch, như trong "sai khác", chẳng có ai làm sai điều gì. Con số ấy cho biết các ngày chênh với trung bình của chúng đến mức nào.

$$4\cdot0{,}9+324\cdot0{,}1=36$$

Với Dray là $36$, với Pell là $1$. Nhưng $36$ cái gì? Mi-li-mét nhân mi-li-mét, thứ ấy chẳng ai mặc được. Căn bậc hai đưa ta về lại mi-li-mét: $\sqrt{36}=6$. Đó là **độ lệch chuẩn**.

| Đảo | Trung bình | Độ lệch | Bình phương | Phương sai | Độ lệch chuẩn |
|---|---:|---:|---:|---:|---:|
| Pell | 2 | −1; +1 | 1; 1 | 1 | 1 mm |
| Dray | 2 | −2; +18 | 4; 324 | 36 | 6 mm |

![Hình 2. Bình phương của các độ lệch, vẽ đúng tỉ lệ. Dray có chín hình vuông nhỏ và một hình khổng lồ, còn hình vuông trung bình có cạnh 6.](figs/02-vi.svg)

Đấy, khác nhau giữa áo khoác và quần bơi là ở đó: $1$ và $6$. Các số này là chính xác, nếu hai đảo đúng như trong thư.

## Ngày tệ có thể hay gặp đến đâu?

Phần lớn các bức thư ngắn hơn thế. Giả sử một đảo chỉ viết "trung bình hai mi-li-mét" rồi thôi. Ở đó, ngày mưa từ $20$ mi-li-mét trở lên có thể hay gặp đến đâu?

Nghe thì tưởng chịu, không ai biết được. Nhưng hãy thử năm ngày một lần. Chỉ riêng những ngày ấy đã góp vào trung bình ít nhất $20\cdot\frac15=4$ mi-li-mét, mà trung bình chỉ có $2$. Các ngày khác không kéo nó xuống được, vì làm gì có mưa âm. Vậy năm ngày một lần là quá nhiều. Trọng lượng của những ngày như thế nhân với $20$ phải nằm gọn trong $2$:

$$\text{trọng lượng}\cdot20\le2,\qquad\text{trọng lượng}\le\frac1{10}$$

Nhiều nhất mười ngày một lần, dù đảo ấy ra sao. Dray đạt đúng mức đó, nên nếu không biết gì thêm thì chẳng ai hạ mức chặn ấy xuống được nữa. Với những thứ có thể xuống dưới $0$, như nhiệt độ, lập luận này hỏng, vì ngày lạnh có thể bù cho ngày nóng.

![Hình 3. Đảo nào có trung bình 2 cũng chỉ có diện tích 2 để tiêu. Khối cao 20 thì rộng nhiều nhất là một phần mười.](figs/03-vi.svg)

Nếu biết cả độ lệch chuẩn, bạn có thể làm lại mẹo ấy với bình phương của các độ lệch. Bình phương cũng không bao giờ âm. Ở Dray, trung bình của chúng là $36$. Một ngày cách trung bình từ $18$ mi-li-mét trở lên có thể hay gặp đến đâu? Đó là ba lần độ lệch chuẩn. Bình phương của nó ít nhất là $324$, vậy

$$\text{trọng lượng}\cdot324\le36,\qquad\text{trọng lượng}\le\frac{36}{324}=\frac19$$

Trọng lượng thật là $\frac1{10}$. Với $k$ lần độ lệch chuẩn thì bình phương ít nhất là $k^2\cdot36$, số $36$ được rút gọn đi, và còn lại $\frac1{k^2}$. Vì thế đảo nào cũng vậy cả:

| Cách trung bình ít nhất | Trọng lượng nhiều nhất | Pell | Dray |
|---|---:|---:|---:|
| 2 lần độ lệch chuẩn | 1/4 | 0 | 1/10 |
| 3 lần độ lệch chuẩn | 1/9 | 0 | 1/10 |
| 10 lần độ lệch chuẩn | 1/100 | 0 | 0 |

Mức chặn này đúng cho mọi hòn đảo, mọi con xúc xắc, mọi cái giá mũ, và vì thế mà nó dè dặt như vậy. Với đảo nào bạn biết rõ hơn, sự thật có thể thấp hơn nhiều. Nhưng cao hơn thì không.

![Hình 4. Mức chặn cho mọi phân bố, và trọng lượng thật ở Pell và ở Dray. Không điểm nào nằm trên đường cong.](figs/04-vi.svg)

## Một phần mười đáng tin đến đâu?

Còn một câu hỏi bỏ ngỏ từ hôm qua. Bác giữ trạm có $100$ buổi sáng mưa trong $1000$ buổi, và bác báo cho ngài thị trưởng "một phần mười". Chỉ do tình cờ thôi, một tỉ lệ như vậy có thể đi lạc khỏi xác suất thật bao xa?

Muốn biết thì phải cộng các ngày lại. Hãy lấy hai ngày ở Pell là người dưng của nhau.

| Ngày đầu | Ngày sau | Tổng | Độ lệch so với 4 | Bình phương |
|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | −2 | 4 |
| 1 | 3 | 4 | 0 | 0 |
| 3 | 1 | 4 | 0 | 0 |
| 3 | 3 | 6 | +2 | 4 |

Bốn dòng nặng bằng nhau, và trung bình của các bình phương là $\frac84=2$. Đó là $1+1$. **Với các biến ngẫu nhiên độc lập, phương sai cộng được với nhau.** Trong bốn dòng thì hai dòng có ngày ướt gặp ngày khô, và chúng bù cho nhau. Nếu ngày sau chỉ chép lại ngày đầu thì tổng là $2$ hoặc $6$, không bao giờ là $4$, và phương sai là $4$. Ở đây lại cần đến người dưng. Bây giờ cũng thấy công bình phương là đáng, vì các độ lệch chuẩn thì *không* cộng được: $\sqrt2$ khoảng $1{,}41$, đâu phải $2$.

Vậy tổng của một trăm ngày độc lập ở Dray có phương sai $100\cdot36=3600$ và độ lệch chuẩn $60$. Trung bình của một trăm ngày ấy là tổng chia cho $100$, và mọi độ lệch cũng được chia cho $100$ theo. Độ lệch chuẩn của nó là $0{,}6$. Một ngày ở Dray có $6$, còn trung bình của một trăm ngày chỉ có một phần mười chừng ấy. Không được một phần trăm đâu: căn bậc hai của $100$ là $10$ thôi.

![Hình 5. Độ lệch chuẩn của trung bình 1, 4, 16 và 64 ngày độc lập ở Dray. Số ngày gấp bốn thì nó còn một nửa.](figs/05-vi.svg)

Ai muốn chính xác gấp đôi thì cần số ngày gấp bốn. Bác đưa thư, người vừa thề sẽ đếm thêm một mùa hè nữa, ngồi phịch xuống ghế.

Còn bác giữ trạm? Hãy cho mỗi buổi sáng số $1$ nếu mưa và số $0$ nếu không. Giả sử xác suất thật là $0{,}1$. Khi đó phương sai của một buổi sáng là

$$0{,}9^2\cdot0{,}1+(-0{,}1)^2\cdot0{,}9=0{,}09$$

và độ lệch chuẩn là $0{,}3$. Với tỉ lệ trong $1000$ buổi sáng độc lập, hãy chia cho $\sqrt{1000}$. Được khoảng $0{,}0095$, chưa đến một phần trăm. Ba lần chừng ấy là khoảng $0{,}03$. Vậy tỉ lệ ấy nằm giữa $0{,}07$ và $0{,}13$ với xác suất ít nhất $\frac89$. Cuốn sổ của bác làm được đến thế, nếu các buổi sáng là người dưng. Buổi sáng thật thì không, ngày ướt thích có bạn, và khi ấy tỉ lệ có thể đi lạc xa hơn. Vậy "một phần mười" là ước lượng tốt, còn chữ số thập phân thứ ba thì trong đó không có.

## Con đường đã đi

![Hình 6. Từ hai số trung bình bằng nhau đến giá trị của một nghìn buổi sáng.](figs/06-vi.svg)

Bác giữ trạm viết lại tấm thiệp thứ hai. Giờ trên đó ghi: "Một chiếc thuyền, mười ngày một lần." Bác đưa thư cất nó vào tấm vải dầu, bên cạnh mấy khổ thơ Alice viết cho trường học ở Dray:

::: {.verse}
**Sải chân**

| Trung bình chỉ điểm giữa,
| Chẳng hay lệch tới đâu.
| Bình phương từng độ lệch
| Cho khỏi xóa lẫn nhau.
|
| Ra trung bình, lấy căn,
| Được một sải chân đều.
| Ngoài mười sải, cùng lắm
| Một phần trăm, chẳng nhiều.
|
| Ngày là người dưng cả
| Thì càng đông càng hay.
| Muốn bớt một nửa lệch,
| Phải gấp bốn số ngày.
:::

Ra đến cửa, bác đưa thư còn quay lại. Suýt nữa thì bác quên tờ giấy gửi nhà bếp: ngày sinh của hai mươi ba vị khách ngồi bàn đầu. Ngài thị trưởng muốn đến ngày sinh ai thì người ấy có một chiếc bánh, mà bác thợ làm bánh chỉ có một cái khuôn. Hai mươi ba ngày trong một năm ba trăm sáu mươi lăm ngày, Alice nghĩ, thế thì rộng chán. Có thật không? Bao nhiêu khách thì dễ có hai người cần cái khuôn vào cùng một ngày?

## Bí mật toán học

> **Phương sai** của biến ngẫu nhiên $X$ có trung bình $\mu=E(X)$ là
>
> $$V(X)=E\big((X-\mu)^2\big)=E(X^2)-\mu^2$$
>
> và **độ lệch chuẩn** của nó là $\sigma=\sqrt{V(X)}$.
>
> **Bất đẳng thức Markov:** nếu $X\ge0$ và $t>0$ thì $P(X\ge t)\le\dfrac{E(X)}t$.
>
> **Bất đẳng thức Chebyshev:** nếu $\sigma>0$ và $k>0$ thì $P(|X-\mu|\ge k\sigma)\le\dfrac1{k^2}$.
>
> **Tổng:** nếu $X$ và $Y$ độc lập thì $V(X+Y)=V(X)+V(Y)$. Trung bình của $n$ giá trị độc lập có cùng trung bình $\mu$ và cùng độ lệch chuẩn $\sigma$ thì có trung bình $\mu$ và độ lệch chuẩn $\sigma/\sqrt n$.

Cách đọc các ký hiệu: $\mu$ (đọc là "muy") là trung bình, $\sigma$ ("xích-ma") là độ lệch chuẩn. $|X-\mu|$ là khoảng cách đến trung bình, không kể dấu. Dạng thứ hai của phương sai thường tính nhanh hơn: ở Dray $E(X^2)=400\cdot0{,}1=40$, và $40-2^2=36$. Dạng ấy có được từ $(X-\mu)^2=X^2-2\mu X+\mu^2$, với trung bình là $E(X^2)-2\mu^2+\mu^2$. Vì sao các phương sai cộng được: gọi $A$ và $B$ là độ lệch của $X$ và $Y$, ta có $(A+B)^2=A^2+2AB+B^2$, và theo quy tắc nhân của câu chuyện trước, phần ở giữa có trung bình $2\cdot0\cdot0=0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Độ lệch | −2 và +18 | Một giá trị cách trung bình bao xa |
| Phương sai | Một hình vuông khổng lồ và chín hình nhỏ | Để dấu trừ khỏi ăn mất dấu cộng |
| Độ lệch chuẩn | Áo khoác 1, quần bơi 6 | Cũng điều ấy, tính bằng mi-li-mét |
| Markov | Khối cao 20 trong diện tích 2 | Mức chặn chỉ từ trung bình, nếu không có gì âm |
| Chebyshev | Không điểm nào trên đường cong | Mức chặn cho tất cả, từ độ lệch chuẩn |
| Trung bình của n ngày | Số ngày gấp bốn, lệch còn một nửa | Để biết tin một phép đếm đến đâu |

## Thử nghĩ xem

1. Ở đảo thứ ba, bốn ngày thì ba ngày không mưa, ngày còn lại mưa $8$ mi-li-mét. Hãy tìm trung bình, phương sai và độ lệch chuẩn. Bạn sẽ viết gì lên tấm thiệp của đảo ấy?
2. Một đảo chỉ viết rằng trung bình của mình là $2$ mi-li-mét. Ngày mưa từ $10$ mi-li-mét trở lên có thể hay gặp đến đâu? Hãy nghĩ ra một đảo đạt đúng mức ấy.
3. Oliver tung một đồng xu cân đối $100$ lần rồi ghi tỉ lệ mặt ngửa. Độ lệch chuẩn của một lần tung là $0{,}5$. Của tỉ lệ ấy thì là bao nhiêu? Muốn nó còn một nửa thì cậu cần tung mấy lần?

::: {.answers}
**Lời giải.** 1. Trung bình là $8\cdot\frac14=2$, lại vẫn thế. Phương sai là $4\cdot\frac34+36\cdot\frac14=12$, độ lệch chuẩn khoảng $3{,}46$ mi-li-mét, nằm giữa Pell và Dray. Áo khoác cho một ngày trong bốn ngày. 2. Trọng lượng nhân $10$ nhiều nhất là $2$, vậy nhiều nhất năm ngày một lần. Mức ấy đạt được khi cứ năm ngày thì một ngày mưa $10$ mi-li-mét, các ngày khác không mưa. 3. $0{,}5/\sqrt{100}=0{,}05$. Muốn được $0{,}025$ cậu cần $400$ lần tung, vì lệch bớt một nửa thì tốn công gấp bốn.
:::

## Ghi chú lịch sử

**Hai người, một bất đẳng thức.** Mức chặn có $k^2$ mang tên nhà toán học Nga Pafnuty Chebyshev, người công bố nó năm 1867, bằng tiếng Nga và tiếng Pháp. Nhưng ông Irénée-Jules Bienaymé người Pháp đã có nó trong một bài báo năm 1853. Hai người quen nhau, và Bienaymé từng dịch một công trình của Chebyshev từ tiếng Nga. Khi một tạp chí ở Paris in bài của Chebyshev, họ đặt bài cũ của Bienaymé ngay phía trước. Lý do của mức chặn chính là lý do trong câu chuyện này: bình phương của độ lệch không thể âm, nên những bình phương lớn chỉ có thể nhận một trọng lượng nhỏ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Irénée-Jules Bienaymé", MacTutor History of Mathematics Archive, Đại học St Andrews.*
