---
title: Kẹo và những que diêm ngăn giữa
form: 2
quote: "Chưa bao giờ có ai hỏi tôi muốn về với ai. Tôi bảo: với đứa giữa."
by: "Viên kẹo thứ tư, về cuộc trò chuyện với một cậu bé rất kỹ tính"
---

Ông Fendrisk xếp bảy viên kẹo thành một hàng trên bàn, vì thứ gì ông cũng xếp thành hàng, rồi nhờ Oliver tìm xem ba đứa trẻ có thể chia kẹo theo bao nhiêu cách. Ba đứa đứng ở phía bên kia bàn. Đó là những đứa vẫn ôm cờ chạy lên cầu thang của tháp, và ai cũng gọi chúng là đứa lớn, đứa giữa và đứa nhỏ. Theo chúng thì chuyện này chẳng cần phải tính.

Các viên kẹo giống hệt nhau. Viên nào cũng gói trong giấy vàng, không ai phân biệt nổi viên này với viên kia. Chính điều đó quyết định ta phải đếm cái gì. Nếu đứa lớn được ba viên, hai đứa kia mỗi đứa hai viên, thì ba viên ấy là ba viên nào cũng chẳng sao. Một **cách chia** chỉ cho biết mỗi đứa được mấy viên, ngoài ra không có gì khác. Ta viết nó bằng ba con số theo thứ tự lớn, giữa, nhỏ, chẳng hạn $(3,2,2)$. Cách chia $(2,3,2)$ là một cách khác, vì ba đứa trẻ không giống nhau, và đứa giữa sẽ nói cho bạn biết ngay điều ấy.

![Hình 1. Cách chia (3, 2, 2). Chỉ có số kẹo trên mỗi đĩa là đáng kể.](figs/01-vi.svg)

## Oliver hỏi ý kiến từng viên kẹo

Oliver bắt đầu từ viên thứ nhất. Cậu cúi xuống, lễ phép hỏi viên kẹo muốn về với ai. Có ba câu trả lời: đứa lớn, đứa giữa hoặc đứa nhỏ. Viên thứ hai cũng có ba câu trả lời, và cứ thế cho đến viên thứ bảy. Theo quy tắc nhân của Chương 1, có

$$3\cdot3\cdot3\cdot3\cdot3\cdot3\cdot3=3^7=2187$$

danh sách trả lời. Nếu bảy viên kẹo đều khác nhau thì đó chính là số cách chia. Ở đây như thế là thừa rất nhiều, vì chỉ có Oliver biết viên nào nói gì, còn bọn trẻ chỉ thấy mình được mấy viên.

Nhưng ở mục 2.2 cậu đã học được một điều. Đếm thừa thì chia cho số cách xếp thứ tự. Bảy viên kẹo có $7!=5040$ thứ tự, thế là cậu chia:

$$\frac{2187}{5040}=0{,}43\ldots$$

Hóa ra không có nổi nửa cách để chia chỗ kẹo này. Ông Fendrisk ngắm con số một lúc. Ông là người tin vào kết quả tính toán, nên ông báo với bọn trẻ rằng không chia được, và kéo cái túi về phía mình.

Quy tắc ở mục 2.2 có một điều kiện: thứ nào cũng phải bị đếm số lần như nhau. Vậy hãy xem mỗi cách chia đã bị đếm mấy lần.

| Cách chia | Phải chọn những gì | Số danh sách trả lời |
|---|---|---|
| $(7,0,0)$ | không phải chọn, cả bảy viên đều nói "đứa lớn" | 1 |
| $(6,1,0)$ | viên nào về với đứa giữa | 7 |
| $(5,1,1)$ | một viên cho đứa giữa, rồi một viên cho đứa nhỏ | $7\cdot6=42$ |
| $(3,2,2)$ | ba trong bảy viên cho đứa lớn, rồi hai trong bốn viên còn lại cho đứa giữa | $\binom73\binom42=35\cdot6=210$ |

![Hình 2. Bốn cách chia và chồng danh sách trả lời của từng cách. Các chồng không bằng nhau.](figs/02-vi.svg)

Có chồng chỉ gồm một danh sách, có chồng gồm 210 danh sách. Không có con số nào để chia chung cho tất cả các chồng ấy. Lối làm "đếm có thứ tự rồi chia" hỏng ngay ở bước thứ hai, và đổi sang số chia nào khác cũng không cứu được.

## Oliver dốc hết túi áo

Cậu dốc túi áo ra, mong tìm được ý gì hay hơn, và thấy một sợi dây, một chiếc cúc và hai que diêm. Cậu đặt hai que diêm chen vào giữa hàng kẹo, rồi bỗng im lặng.

Kẹo nằm trước que diêm thứ nhất là phần của đứa lớn. Kẹo nằm giữa hai que là phần của đứa giữa. Kẹo nằm sau que thứ hai là phần của đứa nhỏ.

![Hình 3. Ba cách chia viết thành những dòng có bảy viên kẹo và hai que diêm. Nếu hai que diêm nằm sát nhau thì đứa giữa không được viên nào.](figs/03-vi.svg)

Từ mỗi cách chia, ta xếp được đúng một dòng như thế. Nhìn mỗi dòng, ta đọc lại được đúng một cách chia: chỉ cần đếm số kẹo đứng trước, đứng giữa và đứng sau hai que diêm. Khi mỗi thứ ở bên này ghép với đúng một thứ ở bên kia, và ngược lại, người ta gọi đó là một **song ánh**. Nhờ vậy, đếm dòng cũng là đếm cách chia. Ở Việt Nam, bài này quen gọi là bài toán chia kẹo Euler.

Hai viên kẹo và ba đứa trẻ là trường hợp đủ nhỏ để vẽ ra cho hết. Mỗi dòng có $2+2=4$ chỗ, và hai que diêm chiếm hai chỗ. Có $\binom42=6$ cách đặt.

![Hình 4. Mọi cách chia hai viên kẹo cho ba đứa trẻ, mỗi cách kèm theo dòng của nó.](figs/04-vi.svg)

Với bảy viên kẹo, mỗi dòng có $7+2=9$ chỗ. Biết hai que diêm nằm ở hai chỗ nào là biết cả dòng, cho nên có

$$\binom92=\frac{9\cdot8}{2\cdot1}=36$$

cách chia. Không ai phải chia những chồng cao thấp khác nhau nữa, vì trên dòng ấy các chỗ khác nhau, dù kẹo thì giống nhau.

::: {.verse}
**Hai que diêm**

| Bảy viên kẹo xếp một hàng,
| Hai que diêm đặt xen ngang làm ngăn.
| Đầu hàng đứa lớn được ăn,
| Cuối hàng đứa nhỏ, giữa phần đứa kia.
:::

Alice thử lại con số. Cô xếp mọi cách chia thành một hình tam giác. Nếu đứa lớn được bảy viên thì có 1 cách chia. Được sáu viên thì có 2 cách, vì viên còn lại về với đứa giữa hoặc đứa nhỏ. Được năm viên thì có 3 cách, cứ thế xuống đến 8 cách. Cộng lại là $1+2+3+4+5+6+7+8=36$.

![Hình 5. Đủ 36 cách chia. Trên mỗi dòng, đứa lớn được cùng một số kẹo. Ba chữ số lần lượt là phần của đứa lớn, đứa giữa, đứa nhỏ.](figs/05-vi.svg)

Với $k$ viên kẹo và $n$ đứa trẻ, lý lẽ vẫn vậy. Số que diêm ít hơn số đứa trẻ một que, tức là $n-1$. Dòng có $k+n-1$ chỗ, và ta chọn chỗ cho que diêm hoặc chọn chỗ cho kẹo. Cũng như chuyện người chèo và người ở lại, hai cách chọn ấy cho cùng một con số:

$$\binom{n+k-1}{n-1}=\binom{n+k-1}{k}$$

Mua bánh cũng là chuyện như thế. Tiệm có bốn loại bánh, và có người mua sáu cái. Người ấy sáu lần gọi tên một loại bánh. Loại nào cũng được gọi lại, và gọi theo thứ tự nào cũng được. Cách chọn như vậy là một **tổ hợp lặp** chập $k$ của $n$: lấy $k$ lần, mỗi lần một trong $n$ loại, và chỉ cần biết mỗi loại được lấy mấy lần. Ở đây $n=4$ và $k=6$. Trong một tập hợp, mỗi thứ chỉ có mặt một lần. Trong túi bánh, một loại có thể có mặt nhiều lần, và một bộ như thế gọi là **đa tập hợp**.

Với bảy viên kẹo, ba đứa trẻ đóng vai các loại bánh. Ta bảy lần gọi tên một đứa, vậy $n=3$ và $k=7$. Và ai đi tìm mọi số nguyên $x,y,z$ từ $0$ trở lên (các số tự nhiên) sao cho $x+y+z=7$ thì người ấy cũng đang chia kẹo.

## Bọn trẻ ra điều kiện

Trong lúc đó bọn trẻ bắt đầu ra điều kiện, mà điều kiện nào nghe cũng có lý.

Điều kiện thứ nhất: không đứa nào phải về tay không. Vậy trước hết cho mỗi đứa một viên. Còn bốn viên thì chia thế nào cũng được, có $\binom{4+2}2=\binom62=15$ cách. Nhìn vào dòng kẹo cũng thấy điều đó. Giữa bảy viên kẹo có sáu khe, và hai que diêm phải nằm ở hai khe khác nhau, nếu không sẽ có đứa chẳng được gì. Lại là $\binom62$. Nói chung, có $\binom{k-1}{n-1}$ cách chia $k$ viên kẹo cho $n$ đứa trẻ sao cho đứa nào cũng được ít nhất một viên.

Điều kiện thứ hai là của đứa lớn: nó muốn được ít nhất ba viên. Mẹo ấy vẫn dùng được. Đưa trước cho nó ba viên rồi chia bốn viên còn lại. Lại có 15 cách.

Điều kiện thứ ba: đứa nhỏ chỉ được nhiều nhất hai viên, vì nó có cái răng đang lung lay. Với điều kiện "nhiều nhất" thì không có gì để đưa trước. Nhưng ta có thể đếm những cách chia hỏng, tức là những cách mà đứa nhỏ được từ ba viên trở lên. Có 15 cách như thế, đúng bằng số cách của đứa lớn, và phần còn lại là những cách dùng được: $36-15=21$. Nếu nhiều đứa cùng bị giới hạn, sẽ có những cách chia hỏng theo hai kiểu một lúc, và phải đếm cẩn thận hơn. Đó là chuyện của Chương 5.

| Điều kiện | Cách làm | Số cách chia |
|---|---|---|
| không có | chọn 2 trong 9 chỗ | 36 |
| đứa nào cũng được ít nhất một viên | đưa trước 3 viên, chia 4 viên | 15 |
| đứa lớn được ít nhất ba viên | đưa trước 3 viên, chia 4 viên | 15 |
| đứa nhỏ được nhiều nhất hai viên | bỏ đi 15 cách có từ ba viên trở lên | 21 |

![Hình 6. Ba điều kiện trong tam giác 36 cách chia. Chấm cam là những cách chia được phép.](figs/06-vi.svg)

Về con số 36, xin dặn thêm một điều. Có 36 cách chia, nhưng nếu nhắm mắt ném từng viên kẹo cho một trong ba đứa thì các cách chia ấy không xuất hiện thường xuyên như nhau. Trong 2187 danh sách trả lời, chỉ 1 danh sách cho đứa lớn cả bảy viên, còn cách chia $(3,2,2)$ có tới 210 danh sách. Những chồng không bằng nhau của Oliver cho biết mỗi cách chia dễ hay khó xảy ra khi chia kẹo bằng may rủi.

## Con đường đã đi

![Hình 7. Từ những câu hỏi dành cho viên kẹo đến một dòng có hai que diêm.](figs/07-vi.svg)

Có 36 cách chia, vì mỗi cách là một dòng gồm bảy viên kẹo và hai que diêm, và hai que diêm chiếm hai trong chín chỗ.

Khi Oliver ngẩng lên thì trên bàn đã sạch kẹo. Trước mặt đứa lớn có ba mảnh giấy vàng, trước mặt hai đứa kia mỗi đứa hai mảnh. Không ai hỏi xem 35 cách còn lại là những cách nào.

Ông Fendrisk vẫn chăm chú nhìn dòng mà Oliver đã vẽ vào sách. Trong mắt ông, đó chẳng phải kẹo, mà là một sợi dây treo bảy lá cờ vàng và hai lá cờ đen, thế là ông có thêm 36 tín hiệu mới. Ông mở ngăn kéo xem còn loại cờ nào có nhiều hơn một lá. Nếu trên dây không chỉ có hai loại cờ mà có nhiều loại, mỗi loại vài lá, thì được bao nhiêu tín hiệu?

## Bí mật toán học

> **Tổ hợp lặp.** Lấy $k$ lần, mỗi lần một trong $n$ loại. Loại nào cũng được lấy lại, và thứ tự không tính. Số kết quả có thể có là
>
> $$\binom{n+k-1}{k}=\binom{n+k-1}{n-1}$$
>
> Đó cũng là số cách chia $k$ thứ giống nhau cho $n$ người khác nhau, và là số nghiệm của $x_1+x_2+\cdots+x_n=k$ trong các số nguyên từ $0$ trở lên.
>
> Nếu mỗi người trong $n$ người phải được ít nhất một thứ thì có $\binom{k-1}{n-1}$ cách, với $k\ge n$.

*Cách đọc các ký hiệu.* Trong chuyện chia kẹo, $k=7$ là số thứ giống nhau, $n=3$ là số đứa trẻ. $x_1$ là phần của đứa thứ nhất, $x_2$ là phần của đứa thứ hai, và cứ thế tiếp tục. Con số ở trên, $n+k-1$, là số chỗ trên dòng: $k$ chỗ cho kẹo và $n-1$ chỗ cho que diêm.

*Vì sao đúng.* Mỗi cách chia ứng với đúng một dòng, và mỗi dòng ứng với đúng một cách chia. Một dòng là một lựa chọn chỗ. Lối đếm này có tên là phương pháp vách ngăn. Không được lấy $n^k$ chia cho $k!$, vì trong $n^k$ các cách chia không bị đếm số lần như nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Song ánh | Cách chia nào cũng có dòng của nó, dòng nào cũng có cách chia của nó | Đếm thứ này bằng cách đếm thứ kia |
| Phương pháp vách ngăn | Bảy viên kẹo và hai que diêm trên chín chỗ | Chia những thứ giống nhau, mua nhiều cái thuộc vài loại |
| Chồng không bằng nhau | Một danh sách cho (7, 0, 0), nhưng 210 danh sách cho (3, 2, 2) | Nhận ra lúc nào không được phép chia |
| Ít nhất | Đưa trước, rồi chia phần còn lại | Giới hạn dưới |
| Nhiều nhất | Tất cả các cách, bỏ đi những cách hỏng | Một giới hạn trên |

## Thử nghĩ xem

1. Mười một viên kẹo cùng loại được chia cho ba đứa trẻ, đứa nào cũng phải được ít nhất hai viên. Có bao nhiêu cách chia?
2. Tiệm bánh có bốn loại bánh, bạn mua sáu cái. Bạn có thể mang về bao nhiêu túi bánh khác nhau?
3. Gieo cùng lúc ba con xúc xắc giống hệt nhau và chỉ xem ra những số nào. Có bao nhiêu kết quả? Oliver bảo là $\frac{216}6=36$, vì có $6^3=216$ lần gieo khác nhau. Cậu sai ở đâu?

::: {.answers}
**Lời giải.** 1. Trước hết cho mỗi đứa hai viên, hết sáu viên. Còn năm viên thì chia tự do: $\binom{5+2}2=\binom72=21$ cách. 2. Chia sáu viên kẹo cho bốn đứa trẻ cũng là câu hỏi này. Ba que diêm và sáu cái bánh chiếm chín chỗ, nên có $\binom93=\frac{9\cdot8\cdot7}{6}=84$ túi. 3. Mỗi kết quả là một tổ hợp lặp chập 3 của 6, nên có $\binom{6+3-1}3=\binom83=56$ kết quả. Oliver chia cho $3!=6$, làm như thể mỗi kết quả bị đếm sáu lần trong 216 lần gieo. Với 1, 2, 3 thì đúng thế, nhưng 1, 1, 2 chỉ bị đếm ba lần, còn 1, 1, 1 chỉ một lần.
:::

## Ghi chú lịch sử

**Một chứng minh như trò đùa.** Năm 1900, Max Planck dùng số cách chia những phần năng lượng giống nhau. Năm 1914, hai nhà vật lý Paul Ehrenfest và Heike Kamerlingh Onnes đưa ra một chứng minh rất ngắn cho con số ấy. Họ viết các phần năng lượng và các vách ngăn giữa chúng thành những ký hiệu trên một dòng, rồi đếm các dòng. Theo triết gia Simon Saunders, Ehrenfest đã viết cho đồng nghiệp Lorentz rằng ông ấy sẽ cười vì chứng minh này "như cười một trò đùa", và rằng "chúng tôi cùng mọi người đã xem đều thấy rất vui". Đó chính là chứng minh bằng kẹo và que diêm.

*Nguồn: Simon Saunders, The concept "indistinguishable", 2020, arXiv 2007.14214.*

**Những hạt giống như kẹo.** Năm 1924, Satyendranath Bose, một thầy giáo vật lý ở Dhaka, gửi cho Albert Einstein một bài viết dài bốn trang. Ông viết rằng ông mạnh dạn gửi bài để Einstein đọc và cho ý kiến. Einstein tự tay dịch bài ấy sang tiếng Đức và cho in. Bose đã đếm các hạt ánh sáng theo một lối mới. Mỗi hạt ở vào một trong nhiều trạng thái, như mỗi viên kẹo về với một trong ba đứa trẻ. Với mỗi trạng thái, ông chỉ cần biết có bao nhiêu hạt, không cần biết đó là những hạt nào. Những hạt được đếm đúng theo lối này ngày nay mang tên ông, gọi là boson.

*Nguồn: MacTutor History of Mathematics Archive, Đại học St Andrews, tiểu sử Satyendranath Bose.*
