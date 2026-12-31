---
title: Mỗi loại đất một trung bình
form: 2
quote: "Mùa thu rồi tôi cho bốn giỏ hẳn hoi, vậy mà ai đi ngang cũng bảo: à, đất cát, chắc hai."
by: "Cây táo cạnh giếng"
---

Ai trọ ở khách sạn đúng tuần hoa táo nở thì được bốc thăm một cây. Vườn táo sau nhà có hai mươi cây, và trong chiếc mũ rơm của bác làm vườn có hai mươi thẻ gỗ ghi số cây. Bác bốc cho mỗi khách một thẻ, mùa thu cây ấy được bao nhiêu táo thì khách hưởng bấy nhiêu. Chỉ có điều bác xem thẻ xong là đút luôn vào túi, đến ngày hái mới lấy ra. Hai năm trước bác còn cho khách biết số. Thế rồi có bà khách tầng hai đêm nào cũng ra hát cho cây của mình nghe, và khách ở các phòng bên đòi trả lại tiền.

Thẻ của Oliver cũng chui vào túi như mọi thẻ khác. Nhưng bà đan giỏ đang đứng ở cổng. Bà đan cả mùa hè mới xong, nên muốn biết ngay cậu đặt mấy giỏ. Oliver làm mặt buồn thiu, đến nỗi bác làm vườn mủi lòng mách cho đúng một lời: đất thịt. Oliver nên đặt mấy giỏ?

![Hình 1. Vườn táo và số giỏ của mùa thu năm ngoái. Ba loại đất, hai mươi cây, và một cây cạnh giếng chẳng giống ai.](figs/01-vi.svg)

## Số 4 trả lời cho một câu hỏi khác

Bác làm vườn có một cuốn sổ. Mùa thu năm ngoái hai mươi cây cho tất cả $80$ giỏ, tính ra mỗi cây $80/20=4$ giỏ. Oliver đã dợm chân ra cổng để đặt bốn.

Muốn trông cậy vào cuốn sổ thì phải tin hai điều. Bàn tay trong mũ không thiên vị thẻ nào, nên mỗi cây có xác suất $1/20$. Và mùa thu này cây nào cũng sẽ cho đúng số giỏ của năm ngoái. Điều thứ hai bác làm vườn tin vì chẳng có gì hơn để tin. Ta tin theo bác, và nhớ rằng đó là một niềm tin.

Alice, cô bé vốn thích bảng biểu, xin xem cuốn sổ rồi xếp các cây theo loại đất.

| Đất | Số giỏ của từng cây | Số cây | Tổng | Trung bình |
|---|---|---:|---:|---:|
| đất cát | 1, 1, 2, 2, 2, 2, 2, 2, 2, 4 | 10 | 20 | 2 |
| đất sét | 4, 4, 5, 6, 6 | 5 | 25 | 5 |
| đất thịt | 5, 6, 7, 8, 9 | 5 | 35 | 7 |

Đất thịt chẳng có miếng thịt nào, đó là dải đất nâu sẫm, tơi xốp, chạy dọc bờ tường. Trên dải đất ấy không cây nào ít đến mức bốn giỏ. Số $4$ là câu trả lời đúng cho một cây mà ta chưa biết gì. Oliver thì đã biết một điều. Cậu gạch đi mười lăm cây không mọc trên đất thịt, còn năm cây thì lấy trung bình. Được $35/5=7$, và cậu đặt bảy giỏ.

![Hình 2. Mỗi chấm là một cây. Loại đất nào cũng có điểm thăng bằng riêng, và cả hai mươi cây gộp lại có thêm một điểm nữa.](figs/02-vi.svg)

Trung bình chỉ lấy trên những trường hợp còn có thể xảy ra gọi là **kỳ vọng có điều kiện**. Điều kiện chính là điều ta vừa nghe được, ở đây là hai chữ "đất thịt". (Trung bình và kỳ vọng là cùng một số, như ở Chương 4.) Gọi $X$ là loại đất của cây được bốc, $Y$ là số giỏ của nó. Khi đó

$$E[Y\mid X=\text{đất thịt}]=7$$

và gạch đứng đọc là "khi đã biết". Với đất cát, số ấy là $2$, với đất sét là $5$. Cây của Oliver vẫn có thể cho năm giỏ hay chín giỏ. Bảy là phỏng đoán tốt nhất của cậu. Tốt hơn các phỏng đoán khác theo nghĩa nào thì phải đợi đến lúc có người bắt cậu trả tiền cho mỗi lần đoán sai, ở câu chuyện thứ năm.

## Từ một dòng ra xác suất mới

Cũng có thể đọc điều ấy từ một cái bảng mà mỗi cặp có một ô, như ở Chương 7. Mỗi loại đất là một dòng, mỗi số giỏ là một cột. Trong ô ghi số cây có đủ cả hai, đem số ấy chia cho $20$ thì được xác suất của ô.

![Hình 3. Cả khu vườn trong một bảng. Ô trống là cặp mà không cây nào có.](figs/03-vi.svg)

Nghe thấy "đất thịt" thì giữ lại một dòng, bỏ hết các dòng khác. Lúc đầu mỗi cây trong dòng ấy có xác suất $1/20$, cả dòng là $5/20=1/4$. Bây giờ năm cây ấy là tất cả những gì có thể xảy ra, nên xác suất của chúng cộng lại phải bằng $1$. Muốn vậy, ta chia cả dòng cho tổng của chính nó. Mỗi cây đất thịt được $\tfrac1{20}:\tfrac14=\tfrac15$. Dòng đất cát có tổng $1/2$, nên ở đó mỗi cây được $1/10$.

![Hình 4. Dòng đất thịt trước và sau khi chia. Các cột đứng nguyên chỗ cũ, chỉ cao lên cho đến khi cả dòng cộng lại bằng một.](figs/04-vi.svg)

Các xác suất mới này là **phân phối có điều kiện** của $Y$. Có chúng rồi thì tính trung bình như mọi khi, lấy giá trị nhân xác suất: $5\cdot\tfrac15+6\cdot\tfrac15+7\cdot\tfrac15+8\cdot\tfrac15+9\cdot\tfrac15=7$. Với đất cát là $1\cdot\tfrac2{10}+2\cdot\tfrac7{10}+4\cdot\tfrac1{10}=2$.

Phải chia cho tổng của dòng, và chỗ này dễ nhầm theo hai kiểu. Kiểu thứ nhất là chia nhầm số. Oliver lấy số $1$ trong ô đất thịt năm giỏ chia cho $20$, được $1/20$. Đó là xác suất bốc trúng một cây đất thịt có năm giỏ, khi chưa ai nói lời nào. Kiểu thứ hai là nhầm dòng với cột. Giả sử có mẩu giấy chỉ ghi "bốn giỏ". Khi ấy chỉ còn ba cây trong cột số $4$, một cây trên đất cát, hai cây trên đất sét. Xác suất của đất cát lúc này là $1/3$. Còn nếu lời mách là "đất cát" thì xác suất của bốn giỏ là $1/10$. Cả hai lần đều đếm đúng cái cây cạnh giếng, một lần giữa ba cây, một lần giữa mười cây.

| Lời mách | Số cây còn lại | Câu hỏi | Xác suất |
|---|---:|---|---:|
| chưa có gì | 20 | đất thịt và năm giỏ | 1/20 |
| "đất thịt" | 5 | năm giỏ | 1/5 |
| "đất cát" | 10 | bốn giỏ | 1/10 |
| "bốn giỏ" | 3 | đất cát | 1/3 |

![Hình 5. Có người thấy bốn giỏ và hỏi cây mọc trên đất nào. Lúc này chỉ còn lại một cột.](figs/05-vi.svg)

Có những dòng không chia được. Vườn còn một góc đất than bùn, và không có cây nào mọc ở đó. Tổng của dòng ấy bằng $0$, nên không có phỏng đoán nào cho "một cây trên đất than bùn". Chẳng ai bốc được cái thẻ như thế.

Cũng có khi lời mách không giúp được gì. Nếu bác làm vườn chỉ nói thẻ nằm ở túi trái hay túi phải thì hai mươi cây vẫn có khả năng như nhau, chẳng khác gì trước, và xác suất của từng số giỏ vẫn y nguyên. Phỏng đoán tốt nhất vẫn là $4$. Ở Chương 2 ta gọi hai điều như vậy là **độc lập**.

## Từ ba trung bình trở về một

Oliver có ba trung bình trong tay và muốn sang năm đỡ tốn công. Khỏi cộng hai mươi cây, cậu lấy trung bình của ba trung bình là xong, $(2+5+7)/3$, được khoảng $4{,}67$. Nhưng sổ ghi $4$. Chỗ táo thừa ra ấy ở đâu mà có?

Có là vì cậu cho năm cây đất thịt nặng ngang với mười cây đất cát. Một nửa số thẻ trong mũ dẫn đến đất cát. Vậy số $2$ phải có trọng số một nửa, còn hai số kia mỗi số một phần tư:

$$\tfrac12\cdot2+\tfrac14\cdot5+\tfrac14\cdot7=1+1{,}25+1{,}75=4$$

![Hình 6. Ở trên, số 2 có trọng số một nửa và thanh cân bằng ở 4. Ở dưới, ba trọng số bằng nhau, và điểm thăng bằng lệch quá về bên phải.](figs/06-vi.svg)

Cách tính ấy lúc nào cũng đúng, mà lý do thì không cần thêm ý tưởng nào mới. Trung bình của một loại đất nhân với số cây trên đất ấy trả lại đúng số giỏ của nó: $10\cdot2$, $5\cdot5$ và $5\cdot7$ là $20$, $25$ và $35$. Cộng lại được đủ $80$ giỏ, chia cho $20$ là trung bình chung. Sách ở trường gọi đó là trung bình có trọng số.

Tuần nào báo cũng có một tin kiểu này. Giả sử bác làm vườn trồng thêm mười cây trên đất cát, mỗi cây cho hai giỏ. Trung bình chung tụt từ $4$ xuống $100/30$, khoảng $3{,}33$. Vườn kém đi chăng? Không có cây nào cho ít hơn, và ba loại đất vẫn giữ trung bình $2$, $5$ và $7$. Chỉ có trọng số là khác. Lương trung bình của một nước cũng vậy, năm nào có nhiều bạn trẻ bắt đầu đi làm thì nó có thể giảm, dù chẳng ai bị bớt lương. Bởi thế, gặp một con số trung bình thì nên hỏi thêm hai điều: trung bình của từng nhóm, và mỗi nhóm có bao nhiêu người.

## Con đường đã đi

![Hình 7. Từ một lời mách đến mỗi loại đất một con số, rồi trở về trung bình chung.](figs/07-vi.svg)

::: {.verse}
**Một lời mách**

| Mũ rơm hai chục thẻ con,
| Chưa ai mách nhỏ thì tròn bốn thôi.
| Bác vừa hé một nửa lời,
| Mười lăm cây táo tức thời gạch đi.
|
| Năm cây còn đứng thầm thì:
| Cứ cân ta lại, việc chi đoán mò?
| Cậu nghe, hết cả đắn đo,
| Xin bà đan bảy giỏ to thu này.
|
| Muốn gom ba số về đây,
| Nhớ cho đất cát mười cây phần nhiều.
| Ít cây thì nhẹ bấy nhiêu,
| Đem ba số ấy chia đều là sai.
:::

Bà đan giỏ ghi "bảy" vào sổ đặt hàng. Rồi bà nhặt dưới cỏ một chùm hoa táo rụng, đặt lên chiếc cân nhỏ. Chùm hoa nặng đúng $3{,}2$ gam, và quán trà muốn biết trong đó có bao nhiêu là sương. Bác làm vườn mở một cuốn sổ khác, nơi bác đã cân bốn trăm chùm hoa, lúc ướt rồi lúc khô. Không chùm nào nặng đúng $3{,}2$ gam. Thế là dòng ấy trống không. Vậy thì hết đường đoán sao?

## Bí mật toán học

> **Phân phối có điều kiện.** Cho hai biến ngẫu nhiên $X$ và $Y$ với bảng phân phối đồng thời $p(x;y)=P(X=x;\,Y=y)$, và $p_X(x)=P(X=x)$ là tổng của dòng $x$. Nếu $p_X(x)>0$ thì
> $$p(y\mid x)=\frac{p(x;y)}{p_X(x)}$$
> là xác suất để $Y=y$ khi đã biết $X=x$. Với mỗi $x$ cố định, các số này có tổng bằng $1$.
>
> **Kỳ vọng có điều kiện.** Nếu $E|Y|<\infty$ thì
> $$g(x)=E[Y\mid X=x]=\sum_y y\,p(y\mid x)$$
>
> **Trung bình của các trung bình.** Mỗi trung bình mang trọng số là xác suất của nhóm mình:
> $$E[Y]=\sum_x E[Y\mid X=x]\,p_X(x)$$
> Tổng lấy qua mọi $x$ có $p_X(x)>0$.

Trong vườn táo, $p(\text{đất thịt};5)=1/20$ và $p_X(\text{đất thịt})=1/4$, nên $p(5\mid\text{đất thịt})=1/5$. Chữ $g$ là một quy tắc, đưa vào một loại đất thì nhận về một số giỏ. Loại đất là một cái tên, nên ở đây $X$ không cần là số. Chỉ $Y$ mới phải là số, vì ta lấy trung bình của nó. Điều kiện $E|Y|<\infty$ nói rằng trung bình của độ lớn là hữu hạn. Có hai mươi cây thì khỏi phải lo, còn với danh sách dài vô hạn thì tổng có thể tăng mãi, và khi ấy không có trung bình.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Điều kiện | Một lời mách của bác làm vườn | Gạch đi những trường hợp không còn xảy ra được |
| Phân phối có điều kiện | Một dòng, phóng to cho đến khi cộng lại bằng một | Xác suất sau khi nghe mách |
| Kỳ vọng có điều kiện | Điểm thăng bằng của một loại đất | Phỏng đoán tốt nhất sau khi nghe mách |
| Dòng và cột | Cây đất cát có cho bốn giỏ không? Cây bốn giỏ có mọc trên đất cát không? | Tách hai câu hỏi nghe rất giống nhau |
| Độc lập | Túi trái hay túi phải | Lời mách không làm đổi phỏng đoán |
| Trung bình của các trung bình | Thanh cân có quả nặng không đều | Trở về trung bình chung |

## Thử nghĩ xem

1. Lớp Một có $12$ em, trung bình mỗi em $3$ cây bút chì. Lớp Hai có $4$ em, trung bình mỗi em $7$ cây. Tính chung cả hai lớp thì trung bình mỗi em có mấy cây? Oliver sẽ nói bao nhiêu?
2. Một người khách khác được mách là "đất sét". Xác suất của $4$, $5$ và $6$ giỏ là bao nhiêu? Hãy tính phỏng đoán tốt nhất từ các xác suất ấy.
3. Có ba cây cho sáu giỏ, hai cây trên đất sét và một cây trên đất thịt. Bác làm vườn chỉ nói "sáu". Xác suất để cây ấy mọc trên đất thịt là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Có $12\cdot3+4\cdot7=64$ cây bút chì và $16$ em, trung bình là $4$. Oliver sẽ lấy $(3+7)/2=5$, tức là cho lớp ít người một trọng số quá lớn. 2. Trong năm cây có hai cây $4$ giỏ, một cây $5$ giỏ, hai cây $6$ giỏ. Các xác suất là $2/5$, $1/5$ và $2/5$, và trung bình là $4\cdot\tfrac25+5\cdot\tfrac15+6\cdot\tfrac25=5$. 3. Cột số $6$ có ba cây, một cây trên đất thịt, nên xác suất là $1/3$. Còn xác suất để một cây đất thịt cho sáu giỏ là $1/5$.
:::

## Ghi chú lịch sử

**Cánh đồng nhớ lâu.** Mùa thu năm 1843, John Lawes và Joseph Gilbert bắt đầu một thí nghiệm với lúa mì mùa đông trên cánh đồng Broadbalk ở Rothamsted, nước Anh. Cánh đồng chia thành nhiều dải. Mỗi dải nhận một cách bón riêng, phân chuồng hay phân khoáng, và có một dải từ năm 1843 đến nay không được bón gì. Vụ đầu gặt vào mùa hè 1844, và năm nào ở đó lúa mì cũng vẫn mọc. Câu hỏi của thí nghiệm chính là câu hỏi của chuyện này: biết dải đất được bón thế nào thì có thể trông đợi bao nhiêu lúa? Lấy một trung bình cho cả cánh đồng thì không trả lời được câu ấy.

*Nguồn: Rothamsted Research, e-RA, "Broadbalk", thí nghiệm R/BK/1.*
