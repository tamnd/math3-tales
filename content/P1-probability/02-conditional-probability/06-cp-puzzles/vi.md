---
title: Ba cánh cửa và một người dẫn trò
form: 2
quote: "Người ta mở tôi ra, sau lưng tôi chẳng có gì, thế mà từ hôm ấy hai người không nhìn mặt nhau nữa."
by: "Cánh cửa số 3, khai với tư cách nhân chứng"
---

Người gác cửa và chị đưa thư đều từng được ăn sáng miễn phí, đều đã đếm cẩn thận, và từ đó hai người đi qua nhau không chào. Sáng thứ năm, họ ngồi trước tòa. Đứng giữa họ là tang vật: ba cánh cửa mà khách sạn cho mượn đến trưa.

Sáng nào cũng vậy, sau một cánh cửa có một bữa sáng miễn phí. Sau hai cánh kia là một cái bàn trống. Khách chỉ vào một cánh, nhưng cánh ấy chưa được mở. Người dẫn trò mở một trong hai cánh còn lại, và sau đó là một cái bàn trống. Rồi người dẫn trò hỏi: "Quý khách có muốn đổi không?"

Giả sử bạn đã chỉ cửa số $1$, còn cửa số $3$ đang mở và chẳng có gì. Bạn giữ cửa $1$, hay đổi sang cửa $2$?

![Hình 1. Cảnh mà người khách nhìn thấy. Khách đã chỉ cửa 1, cửa 3 mở và trống.](figs/01-vi.svg)

Chị đưa thư nói đổi hay không cũng thế. Còn hai cánh cửa, vậy mỗi cánh một nửa. Chị đã chơi nhiều buổi sáng, và khi đổi thì cứ hai lần trúng khoảng một. Người gác cửa bảo phải đổi, vì đổi thì ba lần trúng hai. Ông cũng đã chơi nhiều buổi sáng. Ông quan tòa cũng thấy như chị đưa thư. Nhưng từ vụ mất cái búa, ông đã biết rằng hai trường hợp không nhất thiết nặng bằng nhau.

## Ba trăm buổi sáng với Bodmur

Chủ khách sạn là ông Bodmur, một người buồn buồn mà dễ mến. Những hôm người gác cửa chơi thì chính Bodmur dẫn trò. Vậy trước hết hãy viết ra Bodmur làm những gì. Bản kê này là **mô hình**.

- Bữa sáng được đặt sau một cánh cửa bằng cách rút thăm, mỗi cánh có xác suất $\frac13$.
- Bodmur biết nó ở đâu.
- Lần nào ông cũng mở một cánh cửa, không bao giờ mở cánh khách đã chỉ, không bao giờ mở cánh có bữa sáng.
- Nếu cả hai cánh kia đều trống, ông tung một đồng xu cân đối để chọn.

Bây giờ lấy $300$ buổi sáng mà khách chỉ cửa số $1$, rồi chia chúng theo đúng các xác suất trên.

| Bữa sáng ở sau | Số buổi sáng | Bodmur mở cửa 2 | Bodmur mở cửa 3 |
|---|---:|---:|---:|
| cửa 1 | 100 | 50 | 50 |
| cửa 2 | 100 | 0 | 100 |
| cửa 3 | 100 | 100 | 0 |

Hãy nhìn dòng giữa. Nếu bữa sáng ở sau cửa $2$, Bodmur không được mở cửa $1$ vì khách đã chỉ nó, cũng không được mở cửa $2$. Ông không còn lựa chọn nào. Nếu bữa sáng ở sau cửa $1$ thì ông có hai cánh để chọn, và chỉ một nửa số buổi sáng ấy ông mở cửa $3$.

Ta thấy cửa $3$ mở. Vậy chỉ còn cột cuối, $150$ buổi sáng. Trong đó $50$ buổi có bữa sáng sau cửa $1$, $100$ buổi có bữa sáng sau cửa $2$:

$$\mathbb P(\text{ở sau cửa }2\mid\text{Bodmur mở cửa }3)=\frac{100}{150}=\frac23.$$

![Hình 2. 300 buổi sáng của Bodmur. Màu cam: ông mở cửa 3. Có 100 buổi màu cam với bữa sáng sau cửa 2, mà chỉ có 50 buổi với cửa 1.](figs/02-vi.svg)

Không cần bảng cũng nói được. Ngón tay chỉ đúng cửa trong một phần ba số buổi sáng. Lúc nào Bodmur cũng mở được một cánh trống, nên việc ông mở không nói gì thêm về ngón tay ấy, dù là tốt hay xấu. Đổi thì trúng đúng vào những hôm ngón tay chỉ sai, tức là hai phần ba số buổi sáng.

::: {.verse}
**Cửa tôi và cửa kia**

| Cửa tôi đã chỉ, vẫn cài,
| Dù tôi đúng cửa hay sai, ông cười.
| Cửa kia mở trống, ông mời:
| Cánh ông né tránh, đổi dời hay không?
:::

## Anh bồi mới

Vậy chị đưa thư sai? Alice chỉ hỏi chị một câu: "Những hôm chị chơi thì ai dẫn trò?"

Đó là một anh bồi mới. Hôm ấy Bodmur đi vắng, và không ai dặn anh bữa sáng nằm ở đâu. Anh cứ làm theo những gì mình từng thấy. Anh tung đồng xu rồi mở cửa $2$ hoặc cửa $3$. Thỉnh thoảng chính bữa sáng hiện ra ở đó, quả trứng còn bốc hơi. Anh kêu "Ôi", đóng cửa lại, và buổi sáng ấy không tính.

Đây là một mô hình khác, nên phải có một bảng khác.

| Bữa sáng ở sau | Số buổi sáng | Anh bồi mở cửa 2 | Anh bồi mở cửa 3 |
|---|---:|---:|---:|
| cửa 1 | 100 | 50 | 50 |
| cửa 2 | 100 | 50, lộ bữa sáng | 50 |
| cửa 3 | 100 | 50 | 50, lộ bữa sáng |

Lại vẫn cửa $3$ mở, và chẳng có gì sau đó. Trong cột cuối, $50$ buổi lộ quả trứng bị gạch. Còn lại $50$ buổi có bữa sáng sau cửa $1$ và $50$ buổi sau cửa $2$. Lần này thì đúng là một nửa.

![Hình 3. 300 buổi sáng của anh bồi. Những buổi lộ quả trứng bị gạch đi. Còn lại 50 và 50.](figs/03-vi.svg)

Cả hai người đều đã ghi lại đúng số lần trúng. Với người dẫn trò nào thì khách cũng nhìn thấy y hệt nhau. Nhưng anh bồi rất có thể mở trúng bữa sáng. Nếu bữa sáng ở sau cửa $1$ thì chuyện ấy không bao giờ xảy ra. Nếu nó ở sau một cửa khác thì chuyện ấy xảy ra trong một nửa số buổi sáng. Vậy thấy một cái bàn trống là có thêm lý do để tin cửa $1$, và xác suất của cửa ấy tăng từ $\frac13$ lên $\frac12$. Còn với Bodmur, đằng nào ta cũng thấy một cái bàn trống. Nó không cho biết gì về cửa $1$, nên xác suất vẫn là $\frac13$.

Có thể hình dung thêm một người dẫn trò xấu tính. Ông này chỉ mở một cánh trống khi khách đã chỉ đúng, để dụ khách bỏ đi. Khách chỉ sai thì ông nói ngay, rồi đưa luôn cái khăn lau bát. Gặp ông ấy, đổi thì không bao giờ trúng.

| Người dẫn trò | Biết gì và làm gì | Xác suất trúng khi đổi |
|---|---|---:|
| Bodmur | biết chỗ, luôn mở một cánh trống | 2/3 |
| Anh bồi mới | không biết gì, mở theo đồng xu | 1/2 |
| Người dẫn trò xấu tính | biết chỗ, chỉ mở khi khách chỉ đúng | 0 |

![Hình 4. Lần nào khách cũng thấy cùng một cảnh. Xác suất trúng khi đổi thì tùy người dẫn trò.](figs/04-vi.svg)

Vậy câu hỏi "Có nên đổi không?" chưa có câu trả lời, chừng nào chưa ai nói người dẫn trò biết gì và lần nào cũng làm gì. Viết xong hai điều ấy ra giấy thì hết chuyện để cãi. Hai người lại chào nhau, tuy lúc đầu mới chỉ nhấc mũ.

## Trong nhà có một cậu con trai

Vụ thứ hai là một chiếc áo ngủ. Một gia đình có hai con sắp đến khách sạn, mà khách sạn thì cho mượn áo ngủ. Đã có sẵn một chiếc áo con trai. Có cần ủi thêm một chiếc áo con trai nữa không? Nói cách khác, đứa kia cũng là con trai với xác suất bao nhiêu?

Ở đây cũng phải bắt đầu từ mô hình. Ta viết đứa lớn trước, và coi bốn thứ tự là đồng khả năng. Điều này gần đúng với thực tế. Trường hợp sinh đôi ta để sang bên. Khi ấy trong $400$ gia đình có $100$ nhà hai con trai, $100$ nhà trai trước gái sau, $100$ nhà gái trước trai sau, $100$ nhà hai con gái.

Khách sạn biết rằng trong nhà có con trai. Nhưng biết bằng cách nào?

| Khách sạn biết bằng cách nào | Số nhà còn lại | Trong đó hai con trai | Xác suất |
|---|---:|---:|---:|
| Tờ khai hỏi "Có ít nhất một con trai không?", và câu trả lời là có | 300 | 100 | 1/3 |
| Tờ khai hỏi "Đứa lớn là con trai phải không?", và câu trả lời là phải | 200 | 100 | 1/2 |
| Một trong hai đứa, chọn bằng rút thăm, ra quầy, và đó là con trai | 200 | 100 | 1/2 |

Dòng thứ ba cần xem kỹ hơn. Nhà có hai con trai thì lúc nào cũng là con trai ra quầy, vậy là $100$ lần. Nhà có cả trai lẫn gái thì hai lần mới có một, nên $200$ nhà như thế cho $100$ lần. Cộng lại là $200$.

![Hình 5. 400 gia đình, ba lần. Phần tô màu là phần còn lại sau khi biết tin, màu đậm là hai con trai, màu nhạt là một trai một gái. Ở hình vuông thứ ba, các nhà có cả trai lẫn gái chỉ còn một nửa.](figs/05-vi.svg)

"Nhà ấy có con trai", ở dòng đầu và dòng cuối nghe như nhau. Nhưng ở dòng đầu có người đã xem cả hai đứa, còn ở dòng cuối ta mới chỉ thấy một đứa. **Ta biết một điều bằng cách nào, đó cũng là một phần của mô hình.**

::: {.verse}
**Hỏi trước khi đếm**

| Tin này ai nói thế?
| Họ nhìn, hay đoán ra?
| Hôm nào cũng được kể
| Hay chỉ mỗi hôm qua?
|
| Hỏi xong rồi hãy gạch,
| Gạch xong mới chia phần.
| Một cảnh, bao ngóc ngách,
| Đúng chuyện rồi hãy cân.
:::

## Dấu giày trong kho thức ăn

Vụ thứ ba nghiêm trọng hơn. Một đêm nọ, khi cổng thị trấn đã đóng, có người lẻn vào kho của khách sạn ăn mất cái bánh mận và để lại một dấu giày lớn trên bột mì. Kiểu đế giày ấy hiếm: $1000$ người mới có một. Tình cờ bác thợ may là người đầu tiên được đem giày ra so với dấu ấy, và giày vừa khớp. Không ai xem giày của những người khác.

"Người vô tội có đôi giày như thế với xác suất $\frac1{1000}$," bên buộc tội nói. "Vậy bác thợ may vô tội với xác suất $\frac1{1000}$." Nghe như một điều được nói hai lần. Nhưng người ấy đã đọc ngược một xác suất, giống tấm áp phích của hãng Vàng còn treo trong phòng xử.

Vậy ta đếm. Thị trấn có $5001$ người lớn. Một người đã ăn bánh, và giày người ấy khớp. Còn $5000$ người vô tội, cứ $1000$ người thì một người có đôi giày như thế, vậy là khoảng $5$ người. Vậy cả thảy có chừng sáu người đi giày khớp, mà chỉ một người từng vào kho. Bác thợ may là một trong sáu người ấy, và đến giờ chưa có gì cho thấy bác khác năm người kia. Xác suất để bác là kẻ đã vào kho là khoảng $\frac16$. Công thức Bayes cũng cho như vậy, nếu trước đó mọi người lớn đều đáng ngờ như nhau:

$$\mathbb P(\text{có tội}\mid\text{giày khớp})=\frac{1}{1+5000\cdot\frac1{1000}}=\frac16.$$

![Hình 6. Bên trái là 5000 người lớn vô tội, mỗi người một chấm nhỏ. Các chấm cam to hơn là những người vô tội có giày khớp. Bên phải là tất cả những người có giày khớp, người màu đen là người đã vào kho.](figs/06-vi.svg)

Bác thợ may vô tội với xác suất $\frac56$, đâu phải $\frac1{1000}$. Nói thế không có nghĩa là dấu giày vô dụng. Nó đã nâng mối nghi ngờ từ $\frac1{5001}$ lên $\frac16$. Giả sử ta còn biết chỉ mười người có chìa khóa kho và bác thợ may là một trong số đó. Khi ấy chỉ còn $9$ người vô tội, và cũng công thức này cho $\frac1{1+0{,}009}\approx0{,}991$. Vậy tòa cần cả hai con số: đôi giày hiếm đến đâu, và có bao nhiêu người đáng ngờ.

## Con đường đã đi

![Hình 7. Ba cuộc tranh cãi, và lần nào cũng phải hỏi cùng một câu trước tiên.](figs/07-vi.svg)

Bác thợ may được về nhà. Ông quan tòa vừa mở lời, bảo rằng giờ phải đi tìm năm người còn lại. Rồi ông cúi xuống gầm bàn nhìn đôi giày của chính mình, nhìn khá lâu, và tuyên bố tòa nghỉ hè.

Viên thư ký khóa hầm, lật tấm bảng treo ở cửa và tắt đèn. Nhưng mùa hè cũng có sương, vẫn có nhân chứng nhìn thấy taxi trong sương, và vẫn có người dẫn trò mở cửa. Ông quan tòa đi nghỉ rồi thì ai làm những phép tính ấy?

## Bí mật toán học

> **Mô hình trước đã:** viết ra mọi kết quả, cho mỗi kết quả một trọng số, và nói rõ ta đã biết điều mình biết theo quy tắc nào. Sau đó mới gạch và chia.
>
> **Ba cánh cửa:** người dẫn trò biết chỗ, luôn mở một cánh khác không có phần thưởng, và tung đồng xu cân đối nếu có hai cánh để chọn. Khi ấy đổi thì trúng với xác suất $\frac23$. Nếu người dẫn trò không biết gì, mở theo đồng xu, và cánh cửa tình cờ trống, thì xác suất ấy là $\frac12$.
>
> **Sai lầm của bên buộc tội:** $\mathbb P(\text{khớp}\mid\text{vô tội})$ không phải là $\mathbb P(\text{vô tội}\mid\text{khớp})$. Nếu có $N$ người vô tội, mỗi người khớp với xác suất $q$, và trước đó mọi người đáng ngờ như nhau, thì
>
> $$\mathbb P(\text{có tội}\mid\text{khớp})=\frac1{1+Nq}.$$

Hãy đọc $Nq$ là "trung bình có chừng ấy người vô tội cũng khớp". Hai người có hai đáp số khác nhau thì nên so mô hình của nhau trước, rồi mới so phép tính.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Người dẫn trò là một phần của mô hình | Bodmur và anh bồi mới | Dàn xếp cuộc cãi nhau về ba cánh cửa |
| Cùng một cảnh, khác câu trả lời | Cái bàn trống sau cửa 3 | Nhớ hỏi còn có thể xảy ra chuyện gì khác |
| Biết bằng cách nào | Tờ khai và đứa trẻ ở quầy | Gạch cho đúng trường hợp |
| Đừng đọc ngược một xác suất | Sáu đôi giày cùng khớp | Cân nhắc một chứng cứ |

## Thử nghĩ xem

1. Trò chơi của Bodmur giờ có bốn cánh cửa. Khách chỉ một cánh, và Bodmur, người biết chỗ, luôn mở hai cánh trống trong số các cánh còn lại. Đổi thì trúng với xác suất bao nhiêu?
2. Một gia đình có hai con. Khách sạn hỏi: "Có ít nhất một con gái không?" Câu trả lời là có. Xác suất cả hai đều là con gái là bao nhiêu?
3. Vẫn thị trấn có $5001$ người lớn ấy, nhưng cứ $100$ người vô tội thì một người có đôi giày kia. Mọi người đáng ngờ như nhau. Một người có giày khớp thì có tội với xác suất bao nhiêu?

::: {.answers}
**Lời giải.** 1. Ngón tay chỉ đúng với xác suất $\frac14$, và lúc nào Bodmur cũng làm được phần việc của mình, nên con số ấy giữ nguyên. Ngoài ra chỉ còn một cánh đóng, vậy đổi thì trúng với xác suất $\frac34$. 2. Cũng như với con trai: trong $400$ gia đình còn lại $300$, và $100$ nhà trong số đó có hai con gái. Đáp số là $\frac13$. 3. Có khoảng $50$ người vô tội khớp và một người có tội. Công thức cho $\frac1{1+50}=\frac1{51}$.
:::

## Ghi chú lịch sử

**Người dẫn chương trình tự tay viết thư.** Năm 1975, nhà thống kê Steve Selvin đưa câu đố về ba chiếc hộp cho độc giả của một tạp chí. Ông đặt tên câu đố theo Monty Hall, người dẫn một chương trình truyền hình. Một số độc giả viết thư nói rằng đáp số của ông sai. Selvin trả lời rằng mọi thứ dựa trên điều này: người dẫn biết chìa khóa nằm trong hộp nào, và khi mở được cả hai hộp thì chọn ngẫu nhiên. Monty Hall cũng viết cho ông. Theo Hall, lập luận ấy có một lỗ hổng lớn: khi đã thấy chiếc hộp đầu tiên trống rỗng thì "người chơi không được đổi hộp của mình".

*Nguồn: S. Selvin, "On the Monty Hall Problem", The American Statistician 29, tháng 8 năm 1975, trích đăng trên montyhallproblem.com.*

**Bồ câu thì làm thế nào.** Hai nhà nghiên cứu cho bồ câu chơi trò này. Thay cho cửa là ba cái phím để mổ, thay cho bữa sáng là hạt ngũ cốc. Qua nhiều lượt chơi, bồ câu tiến gần đến cách chơi tốt nhất, kể cả khi người ta thay đổi các xác suất. Người chơi cùng trò ấy, dù tập rất lâu, vẫn không làm được.

*Nguồn: W. T. Herbranson và J. Schroeder, "Are birds smarter than mathematicians?", Journal of Comparative Psychology 124, 2010, phần tóm tắt.*
