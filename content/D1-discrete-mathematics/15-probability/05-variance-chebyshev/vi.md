---
title: Cách trung bình bao xa
form: 2
quote: "Cái ao trung bình sâu ba mươi phân. Làm ơn gửi cho một chiếc thuyền."
by: "Một cô gà mái cả tin"
---

Hai hòn đảo gửi thư đến trạm thời tiết cùng một ngày, và đảo nào cũng kèm theo số trung bình của mình. Đảo Pell trung bình mỗi ngày mưa hai mi-li-mét. Đảo Dray mỗi ngày trung bình mưa hai mi-li-mét. Cả hai cùng hỏi nên mặc gì.

Bác giữ trạm lấy hai tấm thiệp và viết lên mỗi tấm "áo khoác mỏng". Có hai hòn đảo giống nhau thì đỡ tốn mực. Bác đang tìm tem thì cửa mở, bác đưa thư của đảo Dray bước vào, mặc quần bơi, đội mũ bưu tá, túi thư bọc trong tấm vải dầu.

"Ở Dray chẳng ai cần áo khoác đâu," bác ấy nói, vừa chăm chú đọc tấm thiệp vừa nhỏ nước xuống đó. "Mười ngày thì chín ngày không một giọt. Ngày thứ mười trời trút xuống một thể, hai mươi mi-li-mét. Mà phố nào ở Dray cũng dốc về phía nhà bưu điện. Nên hôm ấy cả đảo nằm trên giường, còn tôi thì bơi."

Thế mà trung bình là hai ư? Mười ngày mang đến $9\cdot0+1\cdot20=20$ mi-li-mét, chia ra mỗi ngày $2$. Bức thư không hề nói dối. Còn ở Pell, như lá thư sau đó giải thích, ngày nào cũng mưa: $1$ mi-li-mét hoặc $3$, số ngày mỗi loại ngang nhau. Mỗi ngày cũng $2$, và ở đó thì áo khoác mỏng là vừa khéo.

![Hình 1. Pell và Dray trên hai thanh đòn. Cả hai cùng nằm ngang khi đỡ ở 2, dù các khối xếp chẳng giống nhau chút nào.](figs/01-vi.svg)

::: {.verse}
**Bác đưa thư đảo Dray**

| Chín ngày đảo nắng chang chang,
| Bụi bay mặt phố, mèo vàng ngủ trưa.
| Hôm sau bỗng trút cơn mưa,
| Thư bơi cùng bác, phố vừa thành sông.
| Trung bình chỉ một vũng nông
| Vừa cho chim sẻ đứng trong rửa mình.
| Bác cười, gấp lá thư xinh:
| Mười ngày một bận, một mình bác bơi.
:::

Đáng lẽ trong thư còn phải có thêm con số nào nữa?

## Dấu trừ ăn mất dấu cộng

Đáng lẽ hai bức thư phải cho biết các ngày nằm cách trung bình bao xa. Alice ghi ra **độ lệch** của từng ngày: giá trị của ngày ấy trừ đi trung bình. Ở Pell độ lệch là $-1$ hoặc $+1$, ở Dray là $-2$ hoặc $+18$. Rồi cô bé lấy trung bình của các độ lệch, và đảo nào cũng ra số $0$.

$$-2\cdot0{,}9+18\cdot0{,}1=0$$

Lúc nào cũng thế. Trung bình là chỗ mà thanh đòn nằm ngang, nên bên trái kéo mạnh bao nhiêu thì bên phải kéo mạnh bấy nhiêu. Trừ với cộng ăn hết của nhau.

"Thế thì cứ gạch phắt dấu trừ đi," bác đưa thư nói. Làm vậy cũng được. Trung bình của các khoảng cách là $1$ ở Pell và $2\cdot0{,}9+18\cdot0{,}1=3{,}6$ ở Dray, và hai số ấy chẳng có gì sai. Nhưng còn một cách nữa để khỏi vướng dấu trừ: bình phương thì không âm, $(-2)\cdot(-2)=4$. Hãy bình phương các độ lệch, *rồi mới* lấy trung bình. Đó là **phương sai**; chữ "sai" ở đây nghĩa là chênh lệch, như trong "sai khác". Cách này trông dài hơn, nhưng sẽ có lợi ngay khi ta cộng các ngày với nhau.

$$4\cdot0{,}9+324\cdot0{,}1=36$$

Với Dray là $36$, với Pell là $1$. Nhưng $36$ cái gì? Mi-li-mét nhân mi-li-mét, thứ ấy chẳng ai mặc được. Căn bậc hai đưa ta về lại mi-li-mét: $\sqrt{36}=6$. Đó là **độ lệch chuẩn**.

| Đảo | Trung bình | Độ lệch | Bình phương | Phương sai | Độ lệch chuẩn |
|---|---:|---:|---:|---:|---:|
| Pell | 2 | −1; +1 | 1; 1 | 1 | 1 mm |
| Dray | 2 | −2; +18 | 4; 324 | 36 | 6 mm |

![Hình 2. Bình phương của các độ lệch, vẽ đúng tỉ lệ. Dray có chín hình vuông nhỏ và một hình khổng lồ, còn hình vuông trung bình có cạnh 6.](figs/02-vi.svg)

Vậy áo khoác với quần bơi khác nhau ở chỗ ấy: $1$ và $6$. Các số này là chính xác, nếu hai đảo đúng như trong thư.

## Ngày mưa to nhiều nhất là bao lâu một lần?

Phần lớn các bức thư ngắn hơn thế. Giả sử một đảo chỉ viết "trung bình hai mi-li-mét" rồi thôi. Ở đó, ngày mưa từ $20$ mi-li-mét trở lên nhiều nhất là bao lâu một lần?

Thoạt nghe, ai cũng bảo chịu. Nhưng cứ giả sử là năm ngày một lần. Chỉ riêng những ngày ấy đã góp vào trung bình ít nhất $20\cdot\frac15=4$ mi-li-mét, mà trung bình chỉ có $2$. Các ngày khác không kéo nó xuống được, vì làm gì có mưa âm. Vậy năm ngày một lần là quá nhiều. Trọng lượng của những ngày như thế nhân với $20$ phải nằm gọn trong $2$:

$$\text{trọng lượng}\cdot20\le2,\qquad\text{trọng lượng}\le\frac1{10}$$

Nhiều nhất mười ngày một lần, dù đảo ấy ra sao. Dray đạt đúng mức đó, nên nếu không biết gì thêm thì chẳng ai hạ chặn trên ấy xuống được nữa. Với những thứ có thể xuống dưới $0$, như nhiệt độ, lập luận này hỏng, vì ngày lạnh có thể bù cho ngày nóng.

![Hình 3. Đảo nào có trung bình 2 cũng chỉ có diện tích 2 để dùng. Khối cao 20 thì rộng nhiều nhất là một phần mười.](figs/03-vi.svg)

Nếu biết cả độ lệch chuẩn, bạn có thể dùng lại ý ấy với bình phương của các độ lệch. Bình phương cũng không bao giờ âm. Ở Dray, trung bình của chúng là $36$. Những ngày cách trung bình từ $18$ mi-li-mét trở lên nhiều nhất là bao nhiêu? $18$ là ba lần độ lệch chuẩn. Bình phương khi ấy ít nhất là $324$, vậy

$$\text{trọng lượng}\cdot324\le36,\qquad\text{trọng lượng}\le\frac{36}{324}=\frac19$$

Trọng lượng thật là $\frac1{10}$. Bây giờ thay ba lần bằng $k$ lần độ lệch chuẩn, tức là $6k$ mi-li-mét. Bình phương ít nhất là $k^2\cdot36$, và

$$\text{trọng lượng}\le\frac{36}{k^2\cdot36}=\frac1{k^2}$$

Số $36$ đã được rút gọn. Phương sai nào khác cũng rút gọn được như thế, nên đảo nào cũng vậy cả:

| Cách trung bình ít nhất | Trọng lượng nhiều nhất | Pell | Dray |
|---|---:|---:|---:|
| 2 lần độ lệch chuẩn | 1/4 | 0 | 1/10 |
| 3 lần độ lệch chuẩn | 1/9 | 0 | 1/10 |
| 10 lần độ lệch chuẩn | 1/100 | 0 | 0 |

Chặn trên này đúng cho mọi phân bố. Với đảo nào bạn biết rõ hơn, trọng lượng thật có thể nhỏ hơn nhiều.

![Hình 4. Chặn trên cho mọi phân bố, và trọng lượng thật ở Pell và ở Dray. Không điểm nào nằm phía trên đường cong. Ở mốc 3, Dray chỉ thấp hơn đường cong một chút: 0,100 so với 0,111.](figs/04-vi.svg)

## Khi cộng các ngày với nhau

Còn một câu hỏi bỏ ngỏ từ tối đầu tiên. Bác giữ trạm có $100$ buổi sáng mưa trong $1000$ buổi, và bác báo cho ngài thị trưởng "một phần mười". Chỉ do tình cờ thôi, một tỉ lệ như vậy có thể lệch khỏi xác suất thật bao xa? Tỉ lệ là một tổng chia cho số ngày, nên trước hết ta cần phương sai của một tổng. Hãy lấy hai ngày độc lập ở Pell.

| Ngày đầu | Ngày sau | Tổng | Độ lệch so với 4 | Bình phương |
|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | −2 | 4 |
| 1 | 3 | 4 | 0 | 0 |
| 3 | 1 | 4 | 0 | 0 |
| 3 | 3 | 6 | +2 | 4 |

Bốn dòng nặng bằng nhau, và trung bình của các bình phương là $\frac84=2$. Đó là $1+1$. **Với các biến ngẫu nhiên độc lập, phương sai cộng được với nhau.** Trong bốn dòng thì hai dòng có ngày mưa ít gặp ngày mưa nhiều, và hai độ lệch bù cho nhau. Nếu ngày sau chỉ chép lại ngày đầu thì tổng là $2$ hoặc $6$, không bao giờ là $4$, và phương sai là $4$. Vậy ở đây phải có sự độc lập.

Và đó là lý do nên chịu khó bình phương. Trung bình của các khoảng cách là $1$ với một ngày, mà với tổng của hai ngày thì là $\frac{2+0+0+2}4=1$, nên các khoảng cách không cộng được. Các độ lệch chuẩn cũng không: $\sqrt2$ khoảng $1{,}41$ chứ không phải $2$. Chỉ có phương sai là cộng được.

Vậy tổng của một trăm ngày độc lập ở Dray có phương sai $100\cdot36=3600$ và độ lệch chuẩn $\sqrt{3600}=60$. Trung bình của một trăm ngày ấy là tổng chia cho $100$, và mỗi độ lệch cũng được chia cho $100$ theo. Vậy độ lệch chuẩn của nó là $\frac{60}{100}=0{,}6$. Với một ngày thì là $6$. Một trăm ngày đã làm nó nhỏ đi mười lần, vì căn bậc hai của $100$ là $10$.

![Hình 5. Độ lệch chuẩn của trung bình 1, 4, 16 và 64 ngày độc lập ở Dray. Số ngày gấp bốn thì nó còn một nửa.](figs/05-vi.svg)

Ai muốn chính xác gấp đôi thì cần số ngày gấp bốn. Bác đưa thư vừa mới thề sẽ đếm thêm một mùa hè nữa. Nghe vậy, bác ngồi phịch xuống ghế.

## Một phần mười đáng tin đến đâu?

Giờ đến tỉ lệ của bác giữ trạm. Hãy cho mỗi buổi sáng số $1$ nếu mưa và số $0$ nếu không. Giả sử xác suất thật là $0{,}1$. Khi đó phương sai của một buổi sáng là

$$0{,}9^2\cdot0{,}1+(-0{,}1)^2\cdot0{,}9=0{,}09$$

và độ lệch chuẩn là $0{,}3$. Với tỉ lệ trong $1000$ buổi sáng độc lập, hãy chia cho $\sqrt{1000}$. Được khoảng $0{,}0095$. Ba lần chừng ấy là gần $0{,}03$. Theo chặn trên, các tỉ lệ lệch từ ba lần độ lệch chuẩn trở lên có trọng lượng nhiều nhất $\frac19$. Vậy tỉ lệ ấy nằm giữa $0{,}07$ và $0{,}13$ với xác suất ít nhất $1-\frac19=\frac89$. Điều này đúng nếu các buổi sáng độc lập. Buổi sáng thật thì không, vì sau một ngày mưa hay có ngày mưa nữa, và khi ấy tỉ lệ có thể lệch xa hơn. Vậy "một phần mười" là ước lượng tốt, nhưng ngay chữ số thập phân thứ hai của nó cũng chưa chắc.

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
| Lấy trung bình, khai căn,
| Được sải chân vừa đủ.
| Ngoài mười sải, cùng lắm
| Một phần trăm cư ngụ.
|
| Những ngày không quen nhau
| Thì càng đông càng hay.
| Muốn lệch còn một nửa,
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
| Phương sai | Một hình vuông khổng lồ và chín hình nhỏ | Một số đo cộng được, nếu các ngày độc lập |
| Độ lệch chuẩn | Áo khoác 1, quần bơi 6 | Cũng điều ấy, tính bằng mi-li-mét |
| Markov | Khối cao 20 trong diện tích 2 | Chặn trên chỉ từ trung bình, nếu không có gì âm |
| Chebyshev | Không điểm nào ở phía trên đường cong | Chặn trên cho mọi phân bố, từ độ lệch chuẩn |
| Trung bình của n ngày | Số ngày gấp bốn, lệch còn một nửa | Để biết tin một phép đếm đến đâu |

## Thử nghĩ xem

1. Ở đảo thứ ba, bốn ngày thì ba ngày không mưa, ngày còn lại mưa $8$ mi-li-mét. Hãy tìm trung bình, phương sai và độ lệch chuẩn. Bạn sẽ viết gì lên tấm thiệp của đảo ấy?
2. Một đảo chỉ viết rằng trung bình của mình là $2$ mi-li-mét. Ngày mưa từ $10$ mi-li-mét trở lên nhiều nhất là bao lâu một lần? Hãy nghĩ ra một đảo đạt đúng mức ấy.
3. Oliver tung một đồng xu cân đối $100$ lần rồi ghi tỉ lệ mặt ngửa. Độ lệch chuẩn của một lần tung là $0{,}5$. Độ lệch chuẩn của tỉ lệ ấy là bao nhiêu? Muốn nó còn một nửa thì cậu cần tung mấy lần?

::: {.answers}
**Lời giải.** 1. Trung bình là $8\cdot\frac14=2$, lại vẫn thế. Phương sai là $4\cdot\frac34+36\cdot\frac14=12$, độ lệch chuẩn khoảng $3{,}46$ mi-li-mét, nằm giữa Pell và Dray. Trên thiệp có thể viết: áo khoác, bốn ngày một lần. 2. Trọng lượng nhân $10$ nhiều nhất là $2$, vậy nhiều nhất năm ngày một lần. Mức ấy đạt được khi cứ năm ngày thì một ngày mưa $10$ mi-li-mét, các ngày khác không mưa. 3. $0{,}5/\sqrt{100}=0{,}05$. Muốn được $0{,}025$ cậu cần $400$ lần tung, gấp bốn lần.
:::

## Ghi chú lịch sử

**Hai người, một bất đẳng thức.** Chặn trên có $k^2$ mang tên nhà toán học Nga Pafnuty Chebyshev, người công bố nó năm 1867, bằng tiếng Nga và tiếng Pháp. Nhưng ông Irénée-Jules Bienaymé người Pháp đã có nó trong một bài báo năm 1853. Hai người quen nhau, và Bienaymé từng dịch một công trình của Chebyshev từ tiếng Nga. Khi một tạp chí ở Paris in bài của Chebyshev, họ đặt bài cũ của Bienaymé ngay phía trước. Lý do của bất đẳng thức chính là lý do trong câu chuyện này: bình phương của độ lệch không thể âm, nên những bình phương lớn chỉ có thể nhận một trọng lượng nhỏ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Irénée-Jules Bienaymé", MacTutor History of Mathematics Archive, Đại học St Andrews.*
