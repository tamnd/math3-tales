---
title: Tên thuyền có chữ lặp lại
form: 2
quote: "Họ viết đúng từng chữ. Với những từ khác thì tôi không dám chắc, vì tôi có đọc được đâu."
by: "Bà thuyền trưởng của thuyền Banana"
---

Ngăn kéo thứ ba của chiếc tủ đựng cờ chữ cái, nên có loại đến hai, ba lá. Ông Fendrisk cần chúng để gọi thuyền. Thuyền nào có tin nhắn chờ sẵn thì ông kéo tên thuyền ấy lên, mỗi lá cờ một chữ cái, và thuyền ghé vào. Bà thuyền trưởng của thuyền Banana chỉ đọc được đúng một từ, là tên thuyền của bà. Với bà thế là đủ.

Sáng hôm ấy trên bàn có một tin nhắn cho bà. Oliver lấy trong ngăn kéo ra ba lá chữ A, hai lá chữ N và một lá chữ B. Cậu buộc chúng vào dây, kéo lên, và từ trên xuống dưới người ta đọc được BANANA. Ở cách đó hai dặm, một chiếc thuyền quay mũi.

Ông Fendrisk đứng cách cột cờ ba bước, đưa kính viễn vọng lên ngắm, rồi tái mặt. Mép lá cờ nào cũng có một con số để khỏi thất lạc. Lá treo ở chỗ thứ hai lại là lá A mang số 3. "LÁ A THỨ NHẤT NẰM TẬN DƯỚI CÙNG!" ông hét. "SAI TÊN RỒI!"

![Hình 1. Sợi dây theo ý ông Fendrisk, sợi dây do Oliver buộc, và cái mà thuyền nhìn thấy.](figs/01-vi.svg)

Ông còn tính ra được sai đến mức nào. Sáu lá cờ có $6!=720$ thứ tự, mà chỉ một thứ tự là đúng ý ông. Vậy chiếc thuyền này có tới 719 cái tên sai.

::: {.verse}
**Nhìn từ ngoài khơi**

| Cờ cùng chữ tráo chỗ nhau,
| Ngoài khơi chẳng thấy trước sau đổi dời.
| Tên thuyền đọc vẫn thế thôi,
| Mười hai cách buộc, một lời gọi tên.
:::

## Lá A nào treo ở đâu?

Chiếc thuyền cứ thẳng đường tiến vào, chẳng chút do dự. Alice đứng nhìn. Người ở ngoài khơi thấy chữ, không thấy số. Vậy trước hết phải quyết định đếm cái gì: đếm thứ tự của sáu lá cờ có đánh số, hay đếm những từ đọc được từ ngoài khơi. Có 720 thứ tự. Thế có bao nhiêu từ?

Cô lấy ba lá chữ A, treo lần lượt theo mọi thứ tự vào ba chỗ dành cho chữ A. Từ ngoài khơi nhìn vào, chẳng có gì thay đổi. Ba lá ấy có $3!=6$ thứ tự. Hai lá chữ N cũng đổi chỗ cho nhau được, thêm $2!=2$ thứ tự. Lá chữ B đứng yên.

| Chữ cái | Số lá | Số cách xếp trong nhóm |
|---|---|---|
| A | 3 | $3!=6$ |
| N | 2 | $2!=2$ |
| B | 1 | $1!=1$ |

Mỗi thứ tự của các lá A đi được với mỗi thứ tự của các lá N, cho nên trong 720 thứ tự có $6\cdot2\cdot1=12$ thứ tự cùng hiện ra từ BANANA.

![Hình 2. Mười hai thứ tự cùng hiện ra từ BANANA. Con số nhỏ là số khâu ở mép cờ.](figs/02-vi.svg)

Đến đây ai cũng muốn chia ngay. Nhưng sau chuyện chia kẹo ở mục 2.3, phải hỏi trước đã: các chồng có bằng nhau không? Lấy một từ khác, chẳng hạn NABANA. Từ ấy cũng có ba chỗ cho chữ A, hai chỗ cho chữ N và một chỗ cho chữ B, và các lá cùng chữ cũng đổi chỗ được cho nhau theo đúng 12 cách như thế. Từ nào ghép từ sáu lá cờ này cũng vậy. Các chồng bằng nhau, và số từ là

$$\frac{6!}{3!\,2!\,1!}=\frac{720}{12}=60$$

Một trong 60 từ ấy là tên đúng, vậy có 59 tên sai.

Với một tên ngắn hơn, chỉ liếc qua là thấy hết. Chiếc thuyền chèo ANNA cần hai lá chữ A và hai lá chữ N. Có $4!=24$ thứ tự, mỗi từ hiện ra trong $2!\cdot2!=4$ thứ tự, nên có $\frac{24}4=6$ từ.

![Hình 3. Đủ 24 thứ tự của các lá cờ cho tên ANNA. Chúng nằm thành sáu chồng, mỗi chồng bốn thứ tự.](figs/03-vi.svg)

## Chọn chỗ cho từng chữ

Oliver muốn thấy con số 60 mà không phải dùng đến những con số ở mép cờ. Cậu trải sợi dây chưa buộc gì ra bàn, trên dây có sáu chỗ. Ba lá chữ A cần ba chỗ, mà chúng giống hệt nhau, nên cậu chỉ cần chọn ba trong sáu chỗ. Tiếp theo cậu chọn hai trong ba chỗ còn trống cho chữ N. Còn đúng một chỗ cho chữ B.

| Chữ cái | Số chỗ trống | Số chỗ cần | Số cách chọn |
|---|---|---|---|
| A | 6 | 3 | $\binom63=20$ |
| N | 3 | 2 | $\binom32=3$ |
| B | 1 | 1 | $\binom11=1$ |

![Hình 4. Ghép một từ qua ba bước. Trước hết chọn chỗ cho A, rồi cho N, rồi cho B.](figs/04-vi.svg)

Theo quy tắc nhân, có $20\cdot3\cdot1=60$ từ. Vẫn là con số ấy, mà lần này không có gì bị đếm thừa nên cũng không phải chia.

Viết bằng giai thừa, cách thứ hai là $\frac{6!}{3!\,3!}\cdot\frac{3!}{2!\,1!}\cdot1$. Giản ước một $3!$ thì còn lại đúng phân số của cách thứ nhất.

Cả hai cách đều dùng được cho mọi sợi dây. Giả sử $n$ lá cờ mang $m$ chữ cái khác nhau. Chữ cái thứ nhất có $k_1$ lá, chữ cái thứ hai có $k_2$ lá, cứ thế tiếp tục. Chữ cái cuối cùng có $k_m$ lá. Gộp lại là đủ số cờ, nên $k_1+k_2+\cdots+k_m=n$. Mỗi từ ghép được, sách giáo khoa gọi là một **hoán vị lặp**. Số từ ấy gọi là **hệ số đa thức**, viết là

$$\binom n{k_1,k_2,\ldots,k_m}=\frac{n!}{k_1!\,k_2!\cdots k_m!}$$

Trong số này có những con số ta đã gặp. Nếu mọi lá cờ đều khác nhau thì mỗi $k$ bằng $1$, và ta được $n!$. Nếu chỉ có hai loại, với $k$ và $n-k$ lá, ta được $\binom nk$. Với bảy lá vàng và hai lá đen ở mục 2.3, ta được $\frac{9!}{7!\,2!}=36$, đúng bằng số cách chia bảy viên kẹo.

## Sáu thủy thủ và ba ca trực

Lúc ấy thuyền Banana đã cập bến, và bà thuyền trưởng leo lên tới nơi. Nghe mọi người đang đếm gì, bà bảo trên thuyền bà cũng gặp chuyện y như thế, chỉ khác là với người. Mỗi ngày sáu thủy thủ của bà được chia vào ba ca trực: ba người trực đêm, hai người trực sáng, một người trực trưa. Có bao nhiêu cách phân ca?

Thoạt nghe thì đây là một câu hỏi khác. Các lá chữ A giống nhau, còn các thủy thủ thì không. Nhưng ta có thể viết tên sáu người thành một dòng theo một thứ tự cố định, rồi dưới mỗi tên ghi chữ cái của ca trực: A là đêm, N là sáng, B là trưa. Dưới dòng tên sẽ hiện ra một từ có ba chữ A, hai chữ N và một chữ B. Mỗi cách phân ca là một từ như thế, và mỗi từ như thế là một cách phân ca. Vậy có 60 cách.

![Hình 5. Một cách phân ca là một từ. Dưới tên người thứ hai là chữ A, nghĩa là người ấy trực đêm.](figs/05-vi.svg)

Như vậy hệ số đa thức trả lời được hai câu hỏi: có bao nhiêu thứ tự khi trong các thứ đem xếp có những thứ giống nhau, và có bao nhiêu cách bỏ những thứ khác nhau vào các hộp có số lượng định sẵn.

Nhưng các hộp phải có tên. Chủ nhật, sáu thủy thủ lên bờ thành ba cặp, không có cặp nào là cặp thứ nhất, cũng không có cặp nào là cặp cuối. Nếu các cặp mang tên A, N và B thì có $\frac{6!}{2!\,2!\,2!}=90$ cách. Nhưng cùng ba cặp ấy có thể đặt tên theo $3!=6$ cách. Bỏ tên đi, sáu cách ấy chỉ còn là một. Chia cặp thế nào thì điều đó cũng đúng, nên có $\frac{90}6=15$ cách. Có tên hay không, đó mới là điều quyết định. Hộp có tên thì không bao giờ phải chia thêm lần nữa, dù có những hộp cùng cỡ. Các ca trực có tên, nên vẫn là 60 cách. Hộp không tên thì chỉ phải chia khi có những hộp cùng cỡ, vì chỉ những hộp ấy mới đổi cho nhau được.

## Sợi dây có bốn chỗ

Còn một câu hỏi nữa, là của ông Fendrisk. Ngăn kéo thứ năm của ông đầy ắp cờ đỏ, cờ xanh và cờ vàng. Nếu dây có bốn chỗ, mỗi chỗ treo một trong ba màu ấy, thì có $3^4=81$ tín hiệu. Ông muốn xếp loại chúng theo thành phần. Thành phần của một tín hiệu cho biết mỗi màu có mấy lá, không kể thứ tự.

Ta viết $r$ cho màu đỏ, $b$ cho màu xanh và $y$ cho màu vàng, theo chữ đầu của các từ tiếng Anh "red", "blue", "yellow". Tín hiệu có hai lá đỏ, một lá xanh và một lá vàng thì có thành phần $r^2by$, và có $\frac{4!}{2!\,1!\,1!}=12$ tín hiệu như thế.

![Hình 6. Mười hai tín hiệu có thành phần $r^2by$: hai lá đỏ, một lá xanh và một lá vàng.](figs/06-vi.svg)

| Thành phần | Có mấy thành phần kiểu này | Số tín hiệu của mỗi thành phần | Tổng |
|---|---|---|---|
| bốn lá cùng màu, như $r^4$ | 3 | 1 | 3 |
| ba lá và một lá, như $r^3b$ | 6 | 4 | 24 |
| hai lá và hai lá, như $r^2b^2$ | 3 | 6 | 18 |
| hai, một và một, như $r^2by$ | 3 | 12 | 36 |

Cộng cột cuối cùng được $3+24+18+36=81$, vậy là không thiếu tín hiệu nào. Khi khai triển lũy thừa của một tổng, ta gặp lại đúng bảng này:

$$(r+b+y)^4=(r+b+y)(r+b+y)(r+b+y)(r+b+y)$$

Khai triển nghĩa là lấy từ mỗi ngoặc trong bốn ngoặc ra một chữ, theo mọi cách có thể, rồi cộng tất cả các tích lại. Bốn ngoặc là bốn chỗ trên dây, chữ lấy ra là lá cờ treo ở chỗ ấy. Là tín hiệu thì $rrby$, $rbry$ và $yrbr$ khác nhau. Là tích thì chúng bằng nhau, vì thứ tự các thừa số không quan trọng, và tích nào cũng là $r^2by$. Vì thế $r^2by$ xuất hiện 12 lần, và 12 chính là số đứng trước nó trong kết quả. Đó là lý do con số này mang tên hệ số.

## Con đường đã đi

![Hình 7. Từ lá A treo sai đến lũy thừa của một tổng.](figs/07-vi.svg)

Những lá cờ cùng chữ đổi chỗ cho nhau mà ngoài khơi không ai nhận ra. Vì vậy cứ $3!\cdot2!$ thứ tự lại cho cùng một từ, và 720 thứ tự chỉ còn 60 từ.

Bà thuyền trưởng hỏi tin nhắn cho bà là gì. Ông Fendrisk đưa bà tờ giấy, và vì bà không đọc được nên Alice đọc giúp. Trong giấy báo rằng tên thuyền của bà sắp có bộ cờ mới. Bà thuyền trưởng rất hài lòng. Bà xin những lá cờ cũ, đem buộc quanh buồng lái, đầu dây nối liền với cuối dây. Giờ thì tùy chỗ đứng mà người ta đọc được BANANA, NANABA hay ABANAN. Có bao nhiêu cách xếp các thứ thành vòng tròn, nếu vòng tròn không có chỗ thứ nhất?

## Bí mật toán học

> **Xếp những thứ có phần giống nhau.** Trong $n$ thứ có $k_1$ thứ thuộc loại thứ nhất, $k_2$ thứ thuộc loại thứ hai, cứ thế cho đến $k_m$ thứ thuộc loại cuối cùng, với $k_1+\cdots+k_m=n$. Những thứ cùng loại thì giống nhau. Số cách xếp chúng thành một dòng là
>
> $$\binom n{k_1,\ldots,k_m}=\frac{n!}{k_1!\,k_2!\cdots k_m!}$$
>
> Đó cũng là số cách bỏ $n$ thứ khác nhau vào $m$ hộp có tên, hộp thứ nhất $k_1$ thứ, hộp thứ hai $k_2$ thứ, và cứ thế tiếp tục.
>
> Số này đứng trước $a_1^{k_1}a_2^{k_2}\cdots a_m^{k_m}$ khi khai triển $(a_1+a_2+\cdots+a_m)^n$.

*Cách đọc các ký hiệu.* Với chiếc thuyền, $n=6$, $m=3$, còn $k_1=3$, $k_2=2$, $k_3=1$ là số lá mang chữ A, N và B. Các chữ $a_1$ đến $a_m$ là các số hạng của tổng, trong chuyện màu cờ là $r$, $b$ và $y$. Loại nào không có mặt thì $k=0$ và chẳng làm thay đổi gì, vì $0!=1$.

*Vì sao đúng.* Trước hết cứ đếm như thể mọi thứ đều khác nhau: có $n!$ thứ tự. Mỗi dòng bị đếm một lần cho mỗi cách đổi chỗ những thứ giống nhau, tức là $k_1!\,k_2!\cdots k_m!$ lần, dòng nào cũng thế. Vì vậy được phép chia.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Những thứ giống nhau | Ba lá A đổi chỗ, thuyền không hay biết | Từ có chữ lặp lại, dãy gạch có viên cùng màu |
| Chọn chỗ cho từng chữ | Chọn chỗ cho A, rồi cho N, rồi cho B | Cách thứ hai, không cần chia |
| Hộp có tên | Dưới tên mỗi thủy thủ là chữ cái của ca trực | Chia đội, phân ca, chia bài |
| Hộp không tên | Ba cặp trong ngày chủ nhật | Chia thêm một lần cho số cách xếp các hộp cùng cỡ |
| Lũy thừa của một tổng | Lấy từ mỗi ngoặc một chữ | Tìm một hệ số mà không phải khai triển hết |

## Thử nghĩ xem

1. Từ các chữ cái của LEVEL ghép được bao nhiêu từ, nếu tính cả những từ không có nghĩa?
2. Tám người xuống hai chiếc thuyền, mỗi thuyền bốn người. Có bao nhiêu cách, nếu hai thuyền là Anna và Banana? Có bao nhiêu cách chia thành hai nhóm bốn người, nếu các nhóm không có tên? Và nếu hai nhóm có năm người và ba người thì có gì thay đổi?
3. Trong $(r+b+y)^4$, số nào đứng trước $r^2b^2$, và nó đếm những tín hiệu nào?

::: {.answers}
**Lời giải.** 1. Có hai chữ L, hai chữ E và một chữ V, nên có $\frac{5!}{2!\,2!\,1!}=\frac{120}4=30$ từ. 2. Khi thuyền có tên, có $\frac{8!}{4!\,4!}=70$ cách. Khi nhóm không có tên, mỗi cách chia bị đếm hai lần, nên còn 35 cách. Nhóm năm người và nhóm ba người khác nhau về số người nên không phải chia: $\frac{8!}{5!\,3!}=56$ cách. 3. Đó là $\frac{4!}{2!\,2!}=6$. Nó đếm những tín hiệu có hai lá đỏ và hai lá xanh: hai lá đỏ nằm ở chỗ 1 và 2, 1 và 3, 1 và 4, 2 và 3, 2 và 4, hoặc 3 và 4.
:::

## Ghi chú lịch sử

**Galileo giấu một phát hiện.** Năm 1610, Galileo thấy một điều mới lạ ở sao Thổ. Ông mô tả nó bằng một dãy 37 chữ cái đã bị đảo thứ tự: "smaismrmilmepoetaleumibunenugttauiras". Johannes Kepler tìm cách xếp lại dãy chữ. Ông ghép được một câu thơ tiếng Latin về hai người bạn đồng hành của sao Hỏa, và về sau tự nhận rằng mình đã ở rất xa ý nghĩa thật. Tháng mười một, Galileo cho lời giải: ông đã quan sát thấy hành tinh xa nhất có hình dạng gồm ba phần. Trong 37 chữ cái ấy có nhiều chữ giống nhau, nhưng số cách xếp vẫn lớn đến mức không ai thử hết được.

*Nguồn: The Sidereal Messenger of Galileo Galilei and a part of the preface to Kepler's Dioptrics, bản dịch của E. S. Carlos, Project Gutenberg, sách số 46036.*

**Quy tắc trong sách Lilavati.** Trong sách "Lilavati", nhà toán học Ấn Độ Bhaskara hỏi có thể viết bao nhiêu số bằng các chữ số 2, 2, 1, 1. Quy tắc của ông: lấy số cách xếp như khi các chữ số khác nhau, rồi chia cho số cách xếp của những chữ số giống nhau. Tức là lấy 24 chia cho 2 rồi lại chia cho 2, được 6, và ông viết ra đủ sáu số. Với các chữ số 4, 8, 5, 5, 5, ông cũng làm như vậy và được 20. Những chồng của ANNA chính là những chồng của 2, 2, 1, 1.

*Nguồn: Bhaskara, Lilavati, chương 13, trong: Algebra, with Arithmetic and Mensuration, bản dịch của H. T. Colebrooke, London 1817, archive.org.*
