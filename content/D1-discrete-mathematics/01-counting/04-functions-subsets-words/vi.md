---
title: Vào hay ra, hỏi từng cái đinh
form: 2
quote: "Một nắm là những gì nằm gọn trong bàn tay. Còn sau đó bàn tay làm gì thì tôi không biết."
by: "Bà Brennisk, nói về hộp đinh của mình"
---

Mười cái đinh quý nhất của bà Brennisk đều có tên, nhưng bà không chịu gọi tên cái nào trước mặt những cái khác. Có một cái dài, một cái cong, một cái bằng đồng, một cái đầu vuông, và một cái từng nằm dưới nước cả năm trời, không thích ai hỏi đến chuyện ấy. Không cái nào giống cái nào. Chúng nằm cạnh nhau trong một cái hộp dẹt, và dưới mỗi cái Alice đã viết một số, từ $1$ đến $10$.

Đã sang buổi chiều của Ngày đếm hai lần, và tờ khai của tòa thị chính còn một dòng nữa: "Nắm đinh: có thể có bao nhiêu?" Hồi bà Brennisk chưa quên số khóa, các bác thợ mộc vẫn lấy đinh trong hộp này, khi một cái, khi ba cái, khi sáu cái, rồi tối đem trả. Ở tòa thị chính có người muốn biết cả thảy có thể có bao nhiêu nắm khác nhau.

"Mười nhân mười," Oliver nói. "Một trăm." Cậu lấy cái đinh số $4$, đặt lại vào hộp, rồi lấy cái số $9$. Làm như thế thì đúng là có một trăm cách, và đó là một đáp số rất ổn. Chỉ có điều người ta hỏi chuyện khác.

![Hình 1. Hộp đựng mười cái đinh. Không cái nào giống cái nào.](figs/01-vi.svg)

## Thế nào là một nắm?

Một nắm là một số cái đinh nào đó, tùy bạn chọn. Lấy cái nào trước không quan trọng, vì trong lòng bàn tay chúng nằm lẫn vào nhau. Cả mười cái cũng là một nắm, dành cho bàn tay to. Còn nếu bạn không lấy cái nào thì đó cũng là một nắm có thể có, gọi là nắm rỗng. Tờ khai đâu có bắt ai phải tham.

Alice không bắt đầu với mười cái. Cô bé bắt đầu với ba cái, và bày ra mọi nắm mà cô nghĩ được. Một nắm rỗng. Ba nắm một cái, ba nắm hai cái, và một nắm đủ cả ba. Được $1+3+3+1=8$.

![Hình 2. Tám nắm lấy từ ba cái đinh. Nắm đầu tiên là nắm rỗng.](figs/02-vi.svg)

Với ba cái đinh thì nhìn qua còn biết là không thiếu nắm nào. Với mười cái thì chẳng ai nhìn ra. Cần có một thứ mà kiểu liệt kê theo số đinh không cho: một lý do vì sao lại là $8$.

## Hỏi từng cái đinh

Alice bèn xoay ngược câu hỏi. Cô không hỏi bàn tay muốn lấy đinh nào. Cô hỏi từng cái đinh: vào hay ra? Dưới mỗi cái đinh, cô viết $1$ nếu "vào" và $0$ nếu "ra". Hỏi xong cả mười cái thì trên bàn thợ có một dãy mười chữ số.

![Hình 3. Nắm gồm các đinh 2, 5, 6 và 9, cùng với dãy chữ số của nắm ấy.](figs/03-vi.svg)

Trong một **dãy** như thế, thứ tự là quan trọng: $01$ và $10$ là hai dãy khác nhau. Mỗi nắm cho một dãy, và mỗi dãy mười chữ số $0$ và $1$ lại trả về đúng một nắm: cứ lấy những cái đinh mang số $1$. Đây là một cách ghép cặp mà không bên nào còn thừa, giống như những ngọn đèn buổi sáng, tức là một song ánh. Vậy có bao nhiêu dãy thì có bấy nhiêu nắm.

Mà số dãy thì đếm được bằng quy tắc nhân. Chữ số đầu có $2$ cách, chữ số thứ hai cũng có $2$ cách, dù chữ số đầu là gì, và tiếp tục như vậy:

$$\underbrace{2\cdot2\cdot2\cdots2}_{\text{mười lần}}=2^{10}=1024$$

Với ba cái đinh thì được $2\cdot2\cdot2=8$, và đó chính là lý do còn thiếu lúc nãy.

Còn một cách nhìn nữa. Giả sử bạn đã biết mọi nắm lấy từ mấy cái đinh, rồi có một cái đinh mới được bỏ vào hộp. Mỗi nắm cũ có thể giữ nguyên, hoặc rủ thêm cái đinh mới. Vậy thêm một cái đinh thì mỗi nắm cũ thành hai nắm.

| Số đinh trong hộp | 0 | 1 | 2 | 3 | 4 | 5 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Số nắm | 1 | 2 | 4 | 8 | 16 | 32 | 1024 |

![Hình 4. Hàng trên là bốn nắm lấy từ hai cái đinh. Hàng dưới vẫn là bốn nắm ấy, mỗi nắm thêm đinh số 3.](figs/04-vi.svg)

Hộp trống cũng có một nắm, là nắm rỗng. Vì thế bảng bắt đầu bằng số $1$.

## Cái đinh đã vào

Oliver không tin con số $1024$. Cậu chỉ tin những gì bày ra được trên bàn. Thế là cậu bày từng nắm một, nghĩ ra nắm nào thì bày nắm ấy, ghi vào danh sách, rồi gạt đi bày nắm khác. Cậu làm nhanh, mỗi nắm mười giây. Đến nắm thứ bốn mươi mốt, cậu thấy quen quen. Cậu dò lại danh sách, hóa ra đó là nắm thứ chín.

Cậu cất đinh vào hộp để làm lại từ đầu, và chỉ thấy có chín cái. Cậu tìm dưới bàn. Cậu tìm sau chiếc hòm. Cậu dốc ngược một cái xô vốn đã rỗng sẵn. Cuối cùng cậu ngồi xuống, để nghĩ xem một cái đinh không ở đây cũng không ở kia thì có thể ở đâu, và cậu biết câu trả lời nhanh hơn mình tưởng.

::: {.verse}
**Cái đinh đã vào**

| Chín cái trên bàn thợ,
| Cái thứ mười ở đâu?
| Cậu tìm khắp mọi xó,
| Ngồi xuống, kêu rất lâu.
|
| "Vào hay ra?" cô hỏi.
| "Vào rồi!" cậu kêu la.
| Vào rồi, ghi số 1,
| Còn 0 là đinh ra.
:::

Bà Brennisk, người coi cầu, vốn phải gõ lên từng tấm ván rồi mới tin, rút cái đinh ra, gõ thử, rồi bảo là cái đinh không hề hấn gì. Từ đó trở đi Oliver đứng.

"Nếu làm hết thì cháu mất bao lâu ạ?" cậu hỏi. Alice tính: $1024$ nắm, mỗi nắm mười giây, là $10\,240$ giây. Tức là $2$ giờ $50$ phút $40$ giây, nếu không nắm nào bị bày hai lần. Nhưng với ba mươi cái đinh thì có

$$2^{30}=1\,073\,741\,824$$

nắm, và Oliver sẽ bận khoảng $340$ năm, cả ngày lẫn đêm. Thêm hai mươi cái đinh, một buổi chiều biến thành hơn ba đời người sống trăm tuổi.

## Bản danh sách không quên gì

Các dãy chữ số còn giúp ta lập danh sách. Danh sách của Oliver hỏng vì không có thứ tự. Với các dãy thì có một thứ tự chẳng cần nhớ gì, giống như con số nhảy trên máy đếm. Mỗi bước, chữ số cuối cùng đổi. Khi chữ số cuối đã quay hết một vòng thì chữ số đứng trước đổi, rồi đến chữ số trước nữa.

![Hình 5. Mọi dãy cho bốn cái đinh, từ 0000 đến 1111. Mỗi cột là một nắm, ô đậm nghĩa là "vào".](figs/05-vi.svg)

Không dãy nào hiện ra hai lần, vì máy đếm không bao giờ quay lại. Không dãy nào bị sót, vì máy chỉ dừng khi mọi chữ số đều là $1$. Với bốn cái đinh, máy cho hiện $16$ dãy.

Bấy giờ các bác thợ mộc có một yêu cầu. "Cái dài thì lúc nào chúng tôi cũng mang theo," họ đã dặn, "còn cái cong thì để ở nhà." Cái dài mang số $1$, cái cong mang số $2$. Còn lại bao nhiêu nắm? Chẳng phải gạch bỏ gì cả. Trong mười câu hỏi, hai câu đã có người trả lời hộ. Chỉ còn tám câu để ngỏ:

$$2^8=256$$

![Hình 6. Đinh 1 vào, đinh 2 ra. Còn tám câu hỏi để ngỏ.](figs/06-vi.svg)

## Ba cái lon

Sau cùng, bà Brennisk đặt lên bàn ba cái lon, một đỏ, một xanh, một trắng. Cả mười cái đinh phải vào lon hết, cho khỏi vương vãi nữa. Lon nào để trống cũng được, một lon chứa cả mười cái cũng được. "Có bao nhiêu cách xếp ạ?" Alice hỏi.

Lại là số ba với số mười. Oliver bảo $10^3=1000$, giáo sư Abel bảo $3^{10}=59\,049$, và ai cũng có lý lẽ của mình. Bên nào đúng? Hãy thử với một cái đinh. Một cái đinh thì vào lon đỏ, lon xanh hoặc lon trắng, nên có $3$ cách. Công thức thứ nhất cho $1^3=1$, công thức thứ hai cho $3^1=3$. Công thức thứ hai đúng.

![Hình 7. Mười cái đinh và ba cái lon. Mỗi cái đinh chọn một lon.](figs/07-vi.svg)

Lý do vẫn là một câu hỏi cho mỗi cái đinh, lần này có ba câu trả lời: "Vào lon nào?" Mỗi cái đinh phải trả lời đúng một lần, và chẳng cần hỏi ý những cái đinh khác. Còn hỏi lon "Chứa đinh nào?" thì không được, vì một lon có thể chứa hai cái, hoặc chẳng chứa cái nào. Vậy hãy tìm xem ai là người phải trả lời, rồi viết $3\cdot3\cdots3$, mỗi cái đinh một thừa số. Con số $1000$ thì cũng là đáp số đúng của một thứ khác, vừa nằm trên bàn này một giờ trước: ba vòng số, mỗi vòng chọn một trong mười chữ số.

| Ai phải trả lời | Các câu trả lời | Số cách |
|---|---|---:|
| 10 cái đinh | Vào, ra | $2^{10}=1024$ |
| 10 cái đinh | Lon đỏ, lon xanh, lon trắng | $3^{10}=59\,049$ |
| 3 vòng số | Các chữ số từ 0 đến 9 | $10^3=1000$ |

Một quy tắc cho mỗi cái đinh đúng một cái lon gọi là một **hàm số** đi từ tập hợp đinh đến tập hợp lon, cũng gọi là ánh xạ. Một nắm đinh cũng là một hàm số như thế, đi từ các cái đinh đến hai câu trả lời "vào" và "ra".

## Con đường đã đi

![Hình 8. Tìm xem ai phải trả lời, đếm các câu trả lời, rồi nhân.](figs/08-vi.svg)

Oliver ghi $1024$ vào tờ khai, vẫn đứng. Còn Alice lấy mẩu phấn cuối cùng viết lên nắp hộp:

::: {.verse}
**Mỗi cái đinh một câu hỏi**

| Mỗi đinh chỉ đáp: vào, ra,
| Thêm đinh, số nắm thế là gấp đôi.
| Tay không cũng một nắm rồi,
| Mười đinh, hơn một nghìn thôi, khỏi cần
| Bày ra từng nắm, chỉ nhân:
| Hai hay ba ngả, số lần: số đinh.
:::

Có tiếng gõ cửa, và lần này không phải là mưa. Hai viên thư ký của tòa thị chính đứng ngoài cửa, mỗi người nắm một đầu của cùng một tờ giấy. Họ vừa đếm số dấu trong cùng một cái bảng. Một người được $11$. Người kia được $10$. Từ quảng trường chợ đến đây họ chưa nói với nhau câu nào. Có thể cả hai cùng đúng không? Nếu không thì có tìm ra chỗ sai mà khỏi đếm lại từ đầu được không?

## Bí mật toán học

> **Định nghĩa.** Một **dãy** độ dài $k$ trên tập hợp $A$ gồm $k$ phần tử của $A$ viết theo thứ tự. Thứ tự là quan trọng, và một phần tử có thể có mặt nhiều lần. Nếu $|A|=n$ thì có $n^k$ dãy độ dài $k$.
>
> **Định nghĩa.** Tập hợp $S$ là **tập con** của $A$, viết $S\subseteq A$, nếu mỗi phần tử của $S$ đều thuộc $A$. Tập hợp rỗng và chính $A$ cũng là tập con của $A$.
>
> **Số tập con.** Một tập hợp có $n$ phần tử thì có $2^n$ tập con.
>
> **Số hàm số.** Một hàm số đi từ $A$ đến $B$ cho mỗi phần tử của $A$ đúng một phần tử của $B$. Nếu $|A|=k$ và $|B|=n$, cả hai đều ít nhất là $1$, thì có $n^k$ hàm số đi từ $A$ đến $B$.

Cách đọc các ký hiệu: $n^k$ là tích $n\cdot n\cdots n$ có $k$ thừa số, mỗi phần tử phải trả lời ứng với một thừa số. $\subseteq$ đọc là "là tập con của". Nhiều sách gọi một dãy như thế là một "từ", dù chẳng có nghĩa gì, và $0110$ với $1100$ là hai dãy khác nhau. Quy tắc đầu là quy tắc nhân với $k$ bước, mỗi bước $n$ cách. Hai quy tắc sau suy ra từ đó nhờ ghép cặp. Đánh số các phần tử của $A$ từ $1$ đến $k$ rồi viết các câu trả lời theo thứ tự ấy: mỗi hàm số thành một dãy, và mỗi dãy đến từ một hàm số. Với tập con, các câu trả lời là $0$ và $1$. Tập hợp rỗng có một tập con là $\varnothing$, khớp với $2^0=1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tập con | Một nắm đinh, kể cả nắm rỗng | Chọn mà không cần thứ tự |
| Dãy số 0 và số 1 | Các chữ số dưới những cái đinh | Biến một nắm thành nhiều bước |
| $2^n$ | Thêm một cái đinh, số nắm gấp đôi | Đếm mọi tập con |
| Máy đếm | Các cột từ 0000 đến 1111 | Lập danh sách không quên gì |
| $n^k$ | Mỗi cái đinh chọn một lon | Nhận ra ai phải trả lời |

## Thử nghĩ xem

1. Trong $1024$ nắm, có bao nhiêu nắm gồm ít nhất hai cái đinh?
2. Có bao nhiêu cách xếp ba cái đinh vào bốn cái lon? Còn bốn cái đinh vào ba cái lon?
3. Một bảng mã dùng tín hiệu ngắn và tín hiệu dài, mỗi chữ cái là một dãy từ $1$ đến $4$ tín hiệu. Như vậy có đủ cho $26$ chữ cái tiếng Anh không? Nếu nhiều nhất là $3$ tín hiệu thì có đủ không?

::: {.answers}
**Lời giải.** 1. Bỏ nắm rỗng và mười nắm chỉ có một cái: $1024-1-10=1013$ nắm. 2. Ba cái đinh, mỗi cái có bốn câu trả lời: $4^3=64$ cách. Bốn cái đinh, mỗi cái có ba câu trả lời: $3^4=81$ cách. 3. Dãy dài $1$, $2$, $3$ hoặc $4$, và không dãy nào có hai độ dài, nên ta cộng: $2+4+8+16=30$. Như vậy là đủ. Nếu nhiều nhất là ba tín hiệu thì chỉ có $2+4+8=14$ dãy, không đủ.
:::

## Ghi chú lịch sử

**Sáu chấm dưới đầu ngón tay.** Louis Braille mười lăm tuổi khi ông cho thầy hiệu trưởng xem một cách viết mới dành cho người mù. Chữ được làm bằng những chấm nổi. Mỗi ký hiệu có sáu vị trí, xếp thành hai cột, mỗi cột ba vị trí, và ở mỗi vị trí hoặc có chấm hoặc không. Một trang của Hội Người mù Hoa Kỳ (American Foundation for the Blind) viết rằng có thể tạo ra sáu mươi tư tổ hợp từ một hay nhiều chấm. Con số $2^6=64$ là đúng nếu tính mọi kiểu. Nhưng trong đó có một kiểu không có chấm nào, nên từ một chấm trở lên thì có $63$ kiểu.

*Nguồn: American Foundation for the Blind, "Braille Invents His Code", bảo tàng trực tuyến về Louis Braille.*
