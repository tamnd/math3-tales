---
title: Cách điểm giữa bao xa?
form: 2
quote: "Hai thanh có cùng một điểm giữa. Chỉ có một thanh hất mất mũ của mình."
by: "Oliver, sau cuộc thí nghiệm"
---

"Mười xu," người khách thứ nhất nói. "Mười xu," người khách thứ hai nói, rồi cả hai ngồi xuống cạnh nhau trước bàn ông Edmund, hài lòng vì hợp ý.

Người thứ nhất muốn mua bảo hiểm cho món bánh mì nướng. Sáng nào nhà ông cũng nướng bánh, và thế nào cũng có người làm cháy. Mỗi tháng ông mất 8 xu hoặc 12 xu, và theo sổ chi tiêu thì hai trường hợp xảy ra thường xuyên như nhau. Người thứ hai ở ngay dưới một cầu thang mà người ta sắp khiêng đàn dương cầm lên. Trong 20 lần khiêng đàn thì 19 lần cây đàn lên tới nơi. Còn một lần nó xuống tới nơi, cùng với cả cái cầu thang, và khi ấy thiệt hại là 200 xu.

Cả hai đã tự tính giá công bằng, và cả hai đều tính đúng:

$$\tfrac12\cdot8+\tfrac12\cdot12=10\qquad\text{và}\qquad\tfrac{19}{20}\cdot0+\tfrac1{20}\cdot200=10$$

Tờ thứ nhất ông Edmund ký ngay. Đến tờ thứ hai thì ngòi bút dừng lại giữa chừng. Ai bán hợp đồng bánh mì với giá 10 xu thì cuối tháng lỗ 2 xu hoặc lãi 2 xu. Ai bán hợp đồng đàn dương cầm thì phần nhiều lãi 10 xu, nhưng cũng có thể lỗ 190 xu. Giá công bằng không hề biết tới sự khác nhau này. Như thế, biết giá vẫn chưa phải là biết hết về một bảng. Còn thiếu điều gì?

![Hình 1. Hai thanh có cùng điểm giữ thăng bằng. Các quả cân của bánh mì treo sát điểm ấy, còn đàn dương cầm có một quả cân treo tít đằng xa.](figs/01-vi.svg)

## Các khoảng cách triệt tiêu nhau

Cần thêm một con số nữa, cho biết các giá trị nằm cách trung bình bao xa. Oliver làm đúng như lời ấy. Với mỗi giá trị, cậu ghi khoảng cách tới 10, bên trái mang dấu trừ, bên phải mang dấu cộng, rồi lấy trung bình:

| Hợp đồng | Giá trị | Trọng số | Khoảng cách tới 10 | Trọng số nhân khoảng cách |
|---|---:|---:|---:|---:|
| Bánh mì | 8 | $\frac12$ | $-2$ | $-1$ |
| | 12 | $\frac12$ | $+2$ | $+1$ |
| Đàn | 0 | $\frac{19}{20}$ | $-10$ | $-9{,}5$ |
| | 200 | $\frac1{20}$ | $+190$ | $+9{,}5$ |

Với bánh mì cậu được 0, với cây đàn lại được 0. Thật ra cậu chẳng cần tính. Trung bình là điểm mà sức kéo bên trái bằng sức kéo bên phải, cho nên các khoảng cách có dấu *luôn luôn* triệt tiêu nhau. Toàn bộ ý tưởng của truyện 4.1 là ở đó.

Vì thế phải bỏ dấu đi. Có thể xóa hết các dấu trừ. Khi ấy khoảng cách trung bình của bánh mì là 2, của cây đàn là $\frac{19}{20}\cdot10+\frac1{20}\cdot190=19$. Con số ấy dùng được. Cũng có thể bình phương các khoảng cách, vì bình phương không bao giờ âm. Ông Edmund thích cách sau hơn, và ông không giải thích bằng công thức. Ông mang cả hai thanh ra sân.

## Người múa gậy dẫn đầu dàn nhạc

Giữ cho hai thanh nằm ngang thì ai cũng làm được, thanh này cũng dễ như thanh kia. Nhưng hãy thử quay chúng xem! Oliver phải quay mỗi thanh một vòng quanh ngón tay, như người múa gậy đi đầu dàn nhạc. Thanh bánh mì quay nhẹ nhàng. Thanh đàn dương cầm lúc đầu không chịu quay, rồi sau đó không chịu dừng. Đầu dài của nó quét một vòng quanh sân, hất bay mũ của Oliver, rồi mũ của bác đưa thư, rồi mở luôn một cánh cửa sổ ở tầng trệt.

![Hình 2. Hai thanh khi quay. Xa gấp đôi thì mỗi vòng phải đi quãng đường gấp đôi, và cánh tay đòn cũng dài gấp đôi.](figs/02-vi.svg)

Vì sao quả cân ở xa lại bướng bỉnh như vậy? Hãy treo một quả cân xa gấp đôi. Mỗi vòng nó phải đi xa gấp đôi, tức là phải đạt tốc độ gấp đôi. Mà bàn tay lại đẩy nó qua một cánh tay đòn dài gấp đôi, nên lực đẩy ra tới nơi chỉ còn một nửa. Gấp đôi rồi lại gấp đôi là gấp bốn. Xa gấp ba thì nặng nhọc gấp chín. Một thanh đang quay tính theo **bình phương** của khoảng cách. (Đây là một định luật cơ học mà ta mượn dùng.)

Vậy ta cũng đo như cái thanh: bình phương từng khoảng cách, rồi lấy trung bình theo trọng số.

$$\text{bánh mì:}\quad\tfrac12\cdot2^2+\tfrac12\cdot2^2=4$$

$$\text{đàn:}\quad\tfrac{19}{20}\cdot10^2+\tfrac1{20}\cdot190^2=95+1805=1900$$

Con số này có tên là **phương sai**, viết là $\operatorname{Var}(X)$. Nếu $\mu$ là trung bình của $X$ thì $\operatorname{Var}(X)=\mathbb{E}[(X-\mu)^2]$. (Ký hiệu $\mu$ là chữ m của người Hy Lạp, đọc là "muy".) Bình phương luôn để mắt tới chuyện hiếm nằm ở xa. Trong 1900 của cây đàn, riêng cái trường hợp hai mươi lần mới có một đã góp 1805.

Con số 1900 có một điểm kỳ quặc: đơn vị của nó là xu vuông, mà xu vuông thì chưa ai trông thấy bao giờ. Vì thế ta lấy căn bậc hai để trở về với xu. Căn ấy gọi là **độ lệch chuẩn**, viết là $\sigma$, chữ s của người Hy Lạp, đọc là "xích ma". Với bánh mì, độ lệch chuẩn là $\sqrt4=2$ xu, với cây đàn là $\sqrt{1900}\approx43{,}6$ xu.

Độ lệch chuẩn khác với khoảng cách trung bình. Khoảng cách trung bình của cây đàn là 19. Bình phương nghe theo các giá trị ở xa nhiều hơn, nên ở đây độ lệch chuẩn lớn hơn. Nó cho biết các khoảng cách lớn cỡ nào, còn giới hạn thì nó không đặt ra: 200 cách 10 xa hơn $43{,}6$ rất nhiều.

::: {.verse}
**Người múa gậy**

| Hai thanh nằm lặng ngang tay,
| Đến khi quay thử mới hay khác người.
| Cân gần theo bước thảnh thơi,
| Cân xa hất mũ bay rơi khắp nhà.
|
| Đo từ điểm giữa đo ra,
| Bình phương từng quãng gần xa mà dồn.
| Trung bình một số vuông tròn,
| Lấy căn về lại xu con trong hòm.
:::

## Con đường ngắn

Muốn tìm phương sai, ta có thể bỏ qua các khoảng cách. Lấy bình phương của bánh mì là $(X-10)^2$ rồi khai triển: $X^2-20X+100$. Như đã biết từ truyện 4.4, các trung bình có thể cộng từng cái một. Trung bình của $X$ là 10, nên ta được

$$\mathbb{E}[X^2]-20\cdot10+100=\mathbb{E}[X^2]-100$$

Với một trung bình $\mu$ khác, mọi việc cũng diễn ra như thế và còn lại $\mathbb{E}[X^2]-\mu^2$: **trung bình của bình phương trừ đi bình phương của trung bình.** Thử với cây đàn. Bình phương của nó là 0 hoặc 40 000, có trung bình $\frac1{20}\cdot40\,000=2000$. Bớt đi $10^2=100$ thì đúng là còn $1900$.

## Dịch đi, gấp đôi, chuyển cho ông anh họ

Nếu ông Edmund tính thêm 3 xu tiền tem vào hợp đồng, mọi giá trị dịch sang phải 3, và trung bình cũng vậy. Các khoảng cách vẫn như cũ. **Phương sai giữ nguyên.**

Nếu ông nhân đôi hợp đồng, bánh mì tốn 16 hoặc 24 xu, trung bình là 20. Bây giờ mỗi khoảng cách là 4, mỗi bình phương là 16. Độ lệch chuẩn gấp đôi, nhưng **phương sai gấp bốn**, chứ không phải gấp đôi.

![Hình 3. Khi mọi khoảng cách tăng gấp đôi, hình vuông dựng trên chúng lớn gấp bốn.](figs/03-vi.svg)

Và đây là một cái bẫy. Hai hợp đồng cho *cùng một* món bánh mì gộp lại có phương sai 16, tuy mỗi hợp đồng chỉ có 4. Nhưng giả sử ông Edmund có một người anh họ chịu ký tờ giấy ngược lại: hễ ông Edmund phải trả bao nhiêu thì người anh họ đưa cho ông bấy nhiêu. Tờ giấy của người anh họ cũng có phương sai 4. Gộp cả hai tờ thì trường hợp nào cũng tốn 0 xu. Phương sai của tổng là 0! Vậy phương sai không cộng đơn giản như trung bình. Tất cả tùy vào hai con số gắn với nhau ra sao, và đó là chuyện của Chương 7.

| Hợp đồng | Giá trị | Trung bình | Phương sai | Độ lệch chuẩn |
|---|---:|---:|---:|---:|
| Bánh mì | 8; 12 | 10 | 4 | 2 |
| thêm tiền tem | 11; 15 | 13 | 4 | 2 |
| gấp đôi | 16; 24 | 20 | 16 | 4 |
| của người anh họ | $-8$; $-12$ | $-10$ | 4 | 2 |
| bánh mì và anh họ | 0; 0 | 0 | 0 | 0 |

## Mỗi bảng một cây thước

Giá trị 12 xu có xa trung bình không? Với cây đàn thì chẳng đáng kể. Với bánh mì thì không còn chỗ nào xa hơn. Vậy hãy đo khoảng cách bằng những bước dài $\sigma$:

$$\text{bánh mì, 12:}\quad\frac{12-10}2=1\qquad\text{đàn, 200:}\quad\frac{200-10}{43{,}6}\approx4{,}36$$

Việc này gọi là **chuẩn hóa**: trừ đi trung bình, chia cho độ lệch chuẩn. Con số mới có trung bình 0 và phương sai 1, vì dịch đi thì phương sai không đổi, còn chia cho $\sigma$ thì phương sai chia cho $\sigma^2$. Cách này dùng được cho phút, cho xu, cho cả xăng-ti-mét, và cho biết một giá trị khác thường tới đâu theo thước đo của chính bảng ấy. Chỉ có một điều kiện là $\sigma$ phải khác 0.

![Hình 4. Mỗi bảng có cây thước riêng. Mỗi bước dài bằng một độ lệch chuẩn.](figs/04-vi.svg)

Cũng có những bảng không có cây thước này. Hãy lấy một tấm ván bắt đầu từ 1, có độ dày $\frac2{x^3}$. Nó có trung bình, bằng 2. Nhưng muốn có trung bình của bình phương thì phải cộng $x^2\cdot\frac2{x^3}=\frac2x$, và ta gặp lại nỗi khổ trên bức tường ở truyện 4.2: từ 1 đến 10, từ 10 đến 100, từ 100 đến 1000, đoạn nào cũng góp thêm một lượng như nhau, khoảng $4{,}6$. Trung bình của bình phương là vô cực. Một thanh như thế giữ thăng bằng thì được, còn quay thì không bàn tay nào quay nổi.

## Con đường đã đi

![Hình 5. Từ hai cái giá bằng nhau tới con số thứ hai.](figs/05-vi.svg)

Còn chuyện những chiếc ô ở bữa tiệc: 50 chiếc, mỗi chiếc bị hỏng trên đường về với xác suất $\frac1{10}$. Gió kiểu nào thì trung bình cũng là 5. Giờ ông Edmund tính cả con số thứ hai.

* **Một cơn gió giật chung cho tất cả.** Với xác suất $\frac1{10}$, cả 50 chiếc cùng hỏng. Trung bình của bình phương là $\frac1{10}\cdot2500=250$, phương sai là $250-25=225$, và độ lệch chuẩn là **15**.
* **Nhiều cơn gió nhỏ.** Chiếc ô nào có số phận của chiếc ấy, biết về một chiếc không cho biết gì về những chiếc khác. Bảng cho trường hợp này do máy tính ra. Phương sai là $4{,}5$, độ lệch chuẩn khoảng **2,1**.

![Hình 6. Số ô hỏng trong hai kiểu gió. Cả hai có trung bình 5, và dải xám kéo dài một độ lệch chuẩn về mỗi phía. Chiều cao ở hai biểu đồ dùng tỉ lệ khác nhau.](figs/06-vi.svg)

Tờ thứ hai thì ông vui lòng ký. Muốn ký tờ thứ nhất, ông cần một người anh họ.

Từ đó ông ghi hai con số lên mỗi hợp đồng: trung bình và độ lệch chuẩn. Trông gọn đến nỗi một thư ký bắt đầu vứt các bảng đi cho rộng tủ. Làm vậy có khôn ngoan không? Khi bảng đã mất, chỉ còn trung bình và độ lệch chuẩn, ta còn biết được gì về nó?

## Bí mật toán học

> Cho $X$ là một biến ngẫu nhiên với $\mathbb{E}[X^2]<\infty$. Khi đó $X$ cũng có trung bình. Gọi trung bình ấy là $\mu$.
>
> **Phương sai:**
>
> $$\operatorname{Var}(X)=\mathbb{E}[(X-\mu)^2]=\mathbb{E}[X^2]-\mu^2$$
>
> **Độ lệch chuẩn:** $\sigma=\sqrt{\operatorname{Var}(X)}$.
>
> **Dịch và nhân:** $\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$ với các số cố định $a$ và $b$. Độ lệch chuẩn được nhân với $\lvert a\rvert$.
>
> **Chuẩn hóa:** nếu $\sigma>0$ thì $\dfrac{X-\mu}\sigma$ có trung bình 0 và phương sai 1.
>
> **Hai ví dụ:** một biến ngẫu nhiên bằng 1 với xác suất $p$, ngoài ra bằng 0, có phương sai $p(1-p)$. Phân phối đều từ $a$ đến $b$ có phương sai $\dfrac{(b-a)^2}{12}$.

Ví dụ thứ nhất suy ra từ con đường ngắn: bình phương của 1 là 1, bình phương của 0 là 0, nên $\mathbb{E}[X^2]=p$. Trung bình của $X^k$ gọi là **mômen** bậc $k$. Như vậy trung bình chính là mômen bậc một. Mômen bậc ba nói về một thanh có hai bên khác nhau, mômen bậc bốn nói về các quả cân ở xa. Nếu trung bình của $\lvert X\rvert^k$ hữu hạn thì mọi mômen bậc thấp hơn cũng tồn tại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cùng trung bình, khác rủi ro | Bánh mì và đàn dương cầm | Nhớ hỏi thêm con số thứ hai |
| Phương sai: trung bình của bình phương khoảng cách | Thanh cân không chịu quay | Đo xem các giá trị nằm xa tới đâu |
| Độ lệch chuẩn: căn của phương sai | Xu vuông trở lại thành xu | So được với chính các giá trị |
| Gấp đôi hợp đồng, gấp bốn phương sai | Hình vuông dựng trên khoảng cách | Không vội cộng các phương sai |
| Chuẩn hóa | Mỗi bảng một cây thước | Nói một giá trị khác thường tới đâu |

## Thử nghĩ xem

1. Con xúc xắc cho các số từ 1 đến 6. Trung bình của bình phương là $\frac{91}6$. Hãy tìm phương sai và độ lệch chuẩn.
2. Nhiệt độ nước có trung bình 20 độ C và độ lệch chuẩn 5 độ. Đổi sang độ F thì lấy $\frac95$ lần nhiệt độ rồi cộng 32. Theo độ F, trung bình, độ lệch chuẩn và phương sai là bao nhiêu?
3. Phương sai có thể bằng 0 không? Khi đó bảng trông ra sao?

::: {.answers}
**Lời giải.** 1. Trung bình là $3{,}5$, nên phương sai là $\frac{91}6-\frac{49}4=\frac{35}{12}\approx2{,}92$, và độ lệch chuẩn khoảng $1{,}71$. 2. Trung bình là $\frac95\cdot20+32=68$. Độ lệch chuẩn là $\frac95\cdot5=9$, vì số 32 chỉ dịch mọi thứ đi. Phương sai là 81, còn trước đó là 25. 3. Có. Khi ấy không trọng số nào nằm cách xa trung bình, nên giá trị bằng trung bình với xác suất 1. Hợp đồng lúc nào cũng trả đúng 10 xu có bảng như thế, và thanh của nó chỉ có một cái móc.
:::

## Ghi chú lịch sử

**Một cái tên cho bình phương.** Người ta dùng độ lệch chuẩn trước khi phương sai có tên. Năm 1918, R. A. Fisher viết về những nguyên nhân làm cho các sinh vật khác nhau. Ông thấy nên "dùng bình phương của độ lệch chuẩn làm số đo độ biến thiên", rồi viết tiếp rằng đại lượng ấy sẽ được gọi là "Variance", tức phương sai. Lý do rất thực tế. Khi nhiều nguyên nhân tác động độc lập với nhau, phương sai của chúng cộng lại được, và mỗi nguyên nhân có phần của mình trong tổng số. Với độ lệch chuẩn thì không cộng như thế được.

*Nguồn: MacTutor, Đại học St Andrews: Earliest Known Uses of Some of the Words of Mathematics, mục "Variance".*
