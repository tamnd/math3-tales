---
title: Số mũ không nguyên
form: 2
quote: "Tôi đặt một tấm thảm vuông. Họ gửi tới một tấm thủng góc, kèm một lá thư rất dài nói về cái góc."
by: "Khách quen của cô thợ dệt thảm"
---

Mẩu giấy là của một cô thợ dệt thảm. Thảm của cô tấm nào cũng vuông. Tấm thường làm có cạnh $1$ và diện tích $1$. Nhưng khách lại đặt theo diện tích: cho tôi rộng thêm một chút, diện tích $1+x$ nhé. Thế là cô đứng trước khung cửi mà chưa biết cạnh dài bao nhiêu. Cô muốn có một ngọn đèn chỉ ra điều đó. Ở vạch $x$, chấm sáng phải cao đúng bằng cạnh của hình vuông diện tích $1+x$.

"Thì ra nửa lần của cậu là thế này đây," Alice bảo Oliver. Hai cạnh nhân với nhau thành diện tích. Nếu lũy thừa $\frac12$ cũng theo quy tắc của các lũy thừa khác, thì $(1+x)^{\frac12}$ nhân với chính nó phải là $(1+x)^{\frac12+\frac12}=1+x$. Vậy lũy thừa $\frac12$ chính là cạnh của hình vuông, tức căn bậc hai của $1+x$. Nhưng đèn chỉ biết cộng những phần góp dạng $c_nx^n$, thì làm sao cho ra được một căn bậc hai?

## Hai dải vải và một chỗ hở

Cô thợ trải tấm thảm thường làm ra, đặt bên cạnh một mảnh vải thừa diện tích $x$. "Tôi sẽ cắt mảnh này làm hai dải, một dải khâu vào bên phải, một dải khâu lên trên," cô nói. Mỗi dải dài $1$ nên rộng $\frac x2$. Cạnh bây giờ là $1+\frac x2$. Nhưng hình vuông có cạnh ấy có diện tích

$$\left(1+\frac x2\right)^2=1+x+\frac{x^2}4,$$

nhiều hơn số vải đang có. Ở góc trên bên phải còn hở một ô vuông nhỏ cạnh $\frac x2$.

![Hình 1. Bên trái: tấm thảm khâu thêm hai dải. Vải đã hết, và ở góc còn hở một ô vuông nhỏ. Bên phải: hình vuông có cạnh ấy thì quá lớn, nên phải cắt bớt hai dải mảnh. Hai dải này dài hơn 1.](figs/01-vi.svg)

Hình vuông có cạnh ấy lớn quá mất $\frac{x^2}4$, nên cạnh phải ngắn đi một chút. Cô thợ cắt bớt chừng ấy diện tích, cũng thành hai dải. Cô tính theo chiều dài $1$, nên mỗi dải rộng $\frac{x^2}8$. Bây giờ cạnh là $1+\frac x2-\frac{x^2}8$, và bình phương của cạnh là

$$\left(1+\frac x2-\frac{x^2}8\right)^2=1+x-\frac{x^3}8+\frac{x^4}{64}.$$

Số hạng $x^2$ đã mất, nhưng cô cắt hơi quá tay. Lúc ấy cạnh đã dài $1+\frac x2$, nên mỗi dải dài hơn $1$ một đoạn $\frac x2$. Cả hai dải cộng lại là cắt quá $2\cdot\frac x2\cdot\frac{x^2}8=\frac{x^3}8$. (Góc nơi hai nhát cắt chồng lên nhau trả lại một chút xíu, $\frac{x^4}{64}$.) Vậy hai dải kế tiếp rộng $\frac{x^3}{16}$, và lần này khâu thêm vào. Sau đó, phần sai bắt đầu từ $x^4$.

Oliver tính theo với $x=0{,}2$, tức tấm thảm diện tích $1{,}2$.

| Sau sợi số | Cạnh | Bình phương của cạnh | Thừa hay thiếu |
|---:|---:|---:|---|
| 0 | 1,000000 | 1,000000 | thiếu |
| 1 | 1,100000 | 1,210000 | thừa |
| 2 | 1,095000 | 1,199025 | thiếu |
| 3 | 1,095500 | 1,200120 | thừa |
| 4 | 1,095438 | 1,199983 | thiếu |

Mỗi bước của trò chơi này treo được một nhãn lên một sợi bấc. Nếu còn thừa vải với diện tích $e\,x^n$, hãy khâu thêm hai dải rộng $\frac e2x^n$. Nếu thiếu chừng ấy thì cắt bớt. Phần sai mới bắt đầu từ một lũy thừa cao hơn. Cứ thế ta tìm ra từng nhãn, và ở bước nào cũng chỉ có một cách chọn.

::: {.verse}
**Cái góc**

| Khâu hai dải, góc hở ra,
| Cắt đi hai dải, thế mà còn sai.
| Khâu thêm dải mỏng, sửa hoài,
| Dải sau càng mảnh, càng dài đường kim.
| Cộng vô số dải mà tìm,
| Cạnh kia lộ rõ, lim dim ánh đèn.
:::

## Dãy số quên dừng lại

Khâu thì chậm. Alice nhớ ra một cách nhanh hơn, vốn dành cho số mũ nguyên. Hãy lấy $(1+x)^3=1+3x+3x^2+x^3$, tức ba dấu ngoặc nhân với nhau. Nhãn đứng trước $x^n$ đếm số cách chọn ra $n$ trong ba dấu ngoặc để lấy $x$. Với mỗi cách chọn, ta có thể chọn thêm một trong $3-n$ dấu ngoặc còn lại. Làm thế thì mỗi cách chọn $n+1$ dấu ngoặc được đếm $n+1$ lần, vì dấu ngoặc nào trong đó cũng có thể là cái chọn sau cùng. Vậy muốn từ nhãn $n$ sang nhãn kế tiếp, hãy nhân với $\frac{3-n}{n+1}$:

$$1\;\xrightarrow{\times\frac31}\;3\;\xrightarrow{\times\frac22}\;3\;\xrightarrow{\times\frac13}\;1\;\xrightarrow{\times\frac04}\;0.$$

Đến $n=3$, thừa số là $0$, và từ đó tất cả đều là $0$. Vì thế số mũ nguyên dương chỉ cho hữu hạn nhãn khác $0$. Giờ Alice viết $\frac12$ vào chỗ của số $3$, để xem sẽ ra gì.

| Từ nhãn | Thừa số | Nhãn mới |
|---:|---|---|
| 0 sang 1 | $\frac{1/2}1$ | $\frac12$ |
| 1 sang 2 | $-\frac{1/2}2$ | $-\frac18$ |
| 2 sang 3 | $-\frac{3/2}3$ | $\frac1{16}$ |
| 3 sang 4 | $-\frac{5/2}4$ | $-\frac5{128}$ |
| 4 sang 5 | $-\frac{7/2}5$ | $\frac7{256}$ |

Ba số đầu đúng là các dải vải của cô thợ. Và dãy này không bao giờ hết, vì $\frac12$ trừ một số nguyên không bao giờ bằng $0$.

![Hình 2. Các nhãn khi số mũ là 3 và khi số mũ là một phần hai. Hàng trên gặp thừa số 0 thì dừng. Hàng dưới không bao giờ gặp.](figs/02-vi.svg)

Đèn này chiếu được bao xa? Từ phần góp số $n$ sang phần kế tiếp, độ lớn thay đổi theo thừa số $\frac{|\frac12-n|}{n+1}\,|x|$. Khi $n$ lớn, phân số ấy gần bằng $1$, nên tỉ số tiến về $|x|$. Vòng sáng đi từ vạch $-1$ đến vạch $1$. Mép trái rất hợp lý, vì ở đó tấm thảm có diện tích $0$, chẳng ai đặt nhỏ hơn được nữa.

## Có đúng là cạnh không?

Đã khâu đến đâu thì các nhãn khớp với dải vải đến đó. Nhưng mọi nhãn đều khớp, và đèn chỉ đúng cạnh của tấm thảm, thì đến giờ mới chỉ là hy vọng. Từ sau cái thung lũng của giáo sư Abel, ở xưởng thừng không còn ai tin một ngọn đèn chỉ vì các vạch đọc được.

Gọi đường cong của đèn là $B(x)$, các nhãn $c_n$ lấy theo quy tắc của Alice. Ta phải chứng tỏ $B(x)^2=1+x$. Cách chứng minh đi vòng qua độ dốc, vì độ dốc thì lấy được theo từng sợi bấc. Hãy nhân đèn độ dốc $B'(x)$ với $1+x$ rồi xem các nhãn.

| Nhãn đứng trước | $1$ | $x$ | $x^2$ | $x^3$ |
|---|---:|---:|---:|---:|
| trong $B'(x)$ | $\frac12$ | $-\frac14$ | $\frac3{16}$ | $-\frac5{32}$ |
| trong $x\,B'(x)$ | $0$ | $\frac12$ | $-\frac14$ | $\frac3{16}$ |
| cộng lại | $\frac12$ | $\frac14$ | $-\frac1{16}$ | $\frac1{32}$ |

Hàng cuối bằng một nửa của $1,\frac12,-\frac18,\frac1{16}$, tức các nhãn của chính $B$. Đó không phải là tình cờ. Trước $x^n$, đèn độ dốc có nhãn $(n+1)c_{n+1}$, còn $x$ lần đèn độ dốc có nhãn $nc_n$. Quy tắc của Alice nói $(n+1)c_{n+1}=\left(\frac12-n\right)c_n$. Vậy cả hai cộng lại là

$$\left(\tfrac12-n\right)c_n+n\,c_n=\tfrac12\,c_n.$$

Điều này đúng với mọi $n$, do đó

$$(1+x)\,B'(x)=\tfrac12\,B(x).$$

Bây giờ hãy so bình phương của độ cao ánh sáng với diện tích cần có. Đặt $u(x)=\frac{B(x)^2}{1+x}$. Nếu đèn đúng thì $u$ bằng $1$ ở khắp nơi. Đạo hàm của một thương là đạo hàm của tử nhân mẫu, trừ tử nhân đạo hàm của mẫu, tất cả chia cho bình phương của mẫu. Ở đây đạo hàm của mẫu là $1$, và $2(1+x)B'=B$. Do đó

$$u'(x)=\frac{2B(x)B'(x)(1+x)-B(x)^2}{(1+x)^2}=\frac{B(x)^2-B(x)^2}{(1+x)^2}=0.$$

Một chương trước đã chứng minh: đường cong có độ dốc $0$ ở mọi vạch của một khoảng thì nằm ngang. Ở vạch $0$ chỉ có sợi số $0$ cháy, nên $u(0)=1$. Vậy $u$ bằng $1$ trong cả vòng sáng, và $B(x)^2=1+x$.

![Hình 3. Ánh sáng, bình phương của nó, và bình phương ấy chia cho diện tích 1 + x. Đường cuối cùng nằm ngang.](figs/03-vi.svg)

Còn một chuyện nữa. Số $-1{,}1$ cũng có bình phương $1{,}21$. Liệu có chỗ nào ánh sáng lại là căn âm không? Trong vòng sáng, $1+x$ khác $0$, nên $B(x)$ cũng khác $0$. Đường cong của đèn liên tục, và ở vạch $0$ nó cao $1$. Muốn xuống dưới sàn thì đường cong phải đi qua độ cao $0$. Vậy ánh sáng chính là cạnh tấm thảm, ở mọi vạch trong vòng sáng.

![Hình 4. Cạnh tấm thảm và ngọn đèn sau các sợi số 1, 2, 5 và 10. Ở vạch −1, bốn nét mảnh nằm đúng theo thứ tự ấy, sợi số 1 trên cùng. Đường cong của cạnh dựng đứng ở đó, nên đèn cần nhiều sợi bấc. Quá vạch 1 thì đèn tối.](figs/04-vi.svg)

## Một phần ba, và cả số mũ âm

Quy tắc của Alice không chỉ dùng cho $\frac12$. Hãy đặt một số mũ $a$ khác vào chỗ ấy.

| Số mũ | Các nhãn đầu tiên | Đèn cho ra |
|---|---|---|
| $3$ | $1,\;3,\;3,\;1,\;0$ | $(1+x)^3$, ở mọi vạch |
| $-1$ | $1,\;-1,\;1,\;-1$ | $\frac1{1+x}$, một chuỗi hình học |
| $\frac12$ | $1,\;\frac12,\;-\frac18,\;\frac1{16}$ | cạnh hình vuông diện tích $1+x$ |
| $\frac13$ | $1,\;\frac13,\;-\frac19,\;\frac5{81}$ | cạnh hình lập phương thể tích $1+x$ |
| $-\frac12$ | $1,\;-\frac12,\;\frac38,\;-\frac5{16}$ | $1$ chia cho cạnh hình vuông |

Với mọi phân số $\frac pq$, ba bước ấy vẫn dùng được: tìm ra $(1+x)B'=\frac pqB$, chỉ ra một đường nằm ngang, rồi xét dấu. Đường nằm ngang bây giờ là $B^q$ chia cho $(1+x)^p$. Phép tính này ta bỏ qua. Còn với một số mũ như $\sqrt2$, trước hết phải nói lũy thừa ấy nghĩa là gì. Chương sau sẽ làm việc đó. Từ giờ đến lúc ấy ta tạm tin rằng quy tắc vẫn đúng.

## Tấm thảm diện tích mười

Cô thợ hài lòng và hỏi ngay cạnh của tấm thảm diện tích $10$. Thế là vạch $9$. Bác giữ đèn vặn từng sợi bấc lên: $1$, rồi $5{,}5$, rồi $-4{,}6$, rồi $40{,}9$, rồi $-215{,}4$. Vạch $9$ nằm sâu trong vùng tối.

"Mình mang tấm thảm lại gần đèn đi," Alice nói. Tấm thảm diện tích $10$ là tấm thảm diện tích $\frac{10}9$ được kéo dài gấp ba và nới rộng gấp ba, vì $10=9\cdot\frac{10}9$. Vậy cạnh của nó là $3\sqrt{1+\frac19}$, mà vạch $\frac19$ thì sáng rõ. Thêm bốn sợi sau sợi số $0$ là được $3{,}162276$, còn cạnh đúng là $3{,}162278$.

Với diện tích $2$ còn có chỗ tốt hơn nữa. Bình phương của $\frac75$ là $\frac{49}{25}$, gần bằng $2$, và $2=\frac{49}{25}\cdot\frac{50}{49}$. Vậy cạnh là $\frac75\sqrt{1+\frac1{49}}$, và ta đọc ở vạch $\frac1{49}$, gần như ngay dưới đèn.

| Sau sợi số | Cạnh tấm thảm diện tích 2 | Sai nhiều nhất |
|---:|---:|---:|
| 1 | 1,41428571 | 0,00008 |
| 2 | 1,41421283 | 0,0000008 |
| 3 | 1,41421357 | 0,00000001 |
| 4 | 1,41421356 | 0,0000000002 |

Kể từ sợi số $1$, các phần góp đổi dấu luân phiên và nhỏ dần, nên sai số nhiều nhất bằng phần góp kế tiếp. Mỗi sợi bấc đem về thêm gần hai chữ số.

![Hình 5. Không cần đến các vạch 9 và 1. Hai diện tích 10 và 2 được đọc ở những vạch gần đèn.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Các dải vải và quy tắc cho ra các nhãn. Ánh sáng đúng là cạnh, vì có một đường nằm ngang và vì đường cong không bao giờ cắt sàn.](figs/06-vi.svg)

Cô thợ cuộn vải lại. "Muốn có diện tích $2$ thì tôi đã ra thẳng vạch $1$ rồi," cô nói, "chứ ai lại chọn cái phân số lắt léo như thế." Alice nhìn dọc sàn. Ở vạch $1$, diện tích $1+x$ đúng là $2$, nhưng vạch $1$ là mép sáng. Vạch ấy có đọc được hay không thì thử được. Còn đèn có chỉ đúng cạnh ở đó hay không thì chưa ai nói. "Phải có người ra đó ngồi," Oliver bảo, "rồi đợi xem sao."

## Bí mật toán học

> Với mọi số hữu tỉ $a$ và $-1<x<1$:
>
> $$(1+x)^a=\sum_{n\ge0}\binom an x^n,\qquad\binom an=\frac{a(a-1)\cdots(a-n+1)}{n!},\quad\binom a0=1.$$
>
> Nếu $a$ là một trong các số $0,1,2,\ldots$ thì chuỗi dừng lại và đúng với mọi $x$. Nếu không, bán kính hội tụ của nó là $1$.

Đây là **chuỗi nhị thức**, và $\binom an$ là **hệ số nhị thức**. Với số tự nhiên $a$, hệ số ấy đếm số cách chọn $n$ vật trong $a$ vật, sách giáo khoa còn viết là $C_a^n$. Với $a$ khác thì hệ số không đếm gì cả và có thể âm. Ta tính hệ số sau từ hệ số đứng trước, nhân với $\frac{a-n}{n+1}$. Lũy thừa $(1+x)^{\frac pq}$ với $q\ge1$ là số dương có lũy thừa bậc $q$ bằng $(1+x)^p$. Muốn tính căn của một số lớn, trước hết hãy tách ra một thừa số đã biết căn, sao cho phần còn lại gần $1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lũy thừa một phần hai | Cạnh của tấm thảm vuông | Cho phân số một chỗ trong hàng số mũ |
| Nhãn nối nhãn | Hai dải vải, và một chút sai còn lại | Thấy rằng chỉ có một ngọn đèn khả dĩ |
| Quy tắc thừa số | $\frac{a-n}{n+1}$, chỉ dừng khi gặp $0$ | Viết ngay ra các nhãn |
| Đường nằm ngang | Bình phương của ánh sáng chia cho diện tích | Chứng minh đèn đúng |
| Liên tục và khác $0$ | Ánh sáng không cắt sàn | Chọn căn dương |
| Đổi cỡ | Mang tấm thảm lại gần đèn | Tính căn nhiều chữ số bằng ít sợi bấc |

## Thử nghĩ xem

1. Ngọn đèn của $(1+x)^{\frac23}$ bắt đầu bằng ba nhãn nào? Hãy kiểm tra: nhân đèn này với đèn của $(1+x)^{\frac13}$ thì phải ra gì?
2. Tìm ba nhãn khác $0$ đầu tiên của ngọn đèn cho $\frac1{\sqrt{1-x^2}}$.
3. Số $\frac54$ có lập phương là $\frac{125}{64}$, gần bằng $2$. Hãy dùng điều đó để tìm cạnh của hình lập phương thể tích $2$, chỉ với hai sợi bấc sau sợi số $0$.

::: {.answers}
**Lời giải.** 1. $1,\ \frac23,\ -\frac19$, vì $\frac23\cdot\frac{-1/3}2=-\frac19$. Tích phải là $1+x$. Tính đến $x^2$: $1+\left(\frac23+\frac13\right)x+\left(-\frac19+\frac29-\frac19\right)x^2=1+x$. 2. Đặt $-x^2$ vào ngọn đèn của số mũ $-\frac12$: $1+\frac12x^2+\frac38x^4+\cdots$, vậy các nhãn là $1,\frac12,\frac38$. 3. $2=\frac{125}{64}\cdot\frac{128}{125}$, nên cạnh là $\frac54\left(1+\frac3{125}\right)^{\frac13}\approx\frac54\left(1+\frac1{125}-\frac1{15625}\right)=1{,}25992$.
:::

## Ghi chú lịch sử

**Nhân nó với chính nó.** Trong lá thư dài viết tháng 10 năm 1676, Isaac Newton kể ông đã tìm ra chuỗi này thế nào hồi còn trẻ. Khi ấy ông đang tính các diện tích, và ông đoán quy tắc từ những số mũ nguyên. Để thử, ông lấy $1-\frac12x^2-\frac18x^4-\frac1{16}x^6$ và cứ thế tiếp tục, rồi nhân với chính nó. Kết quả là $1-x^2$, còn các số hạng khác biến mất dần khi chuỗi kéo dài. Từ đó ông bỏ hẳn lối đoán. Rồi dịch hạch ập đến, và ông viết rằng nó buộc ông phải chạy đi nơi khác và nghĩ sang chuyện khác.

*Nguồn: "Copy of a letter from Newton to Henry Oldenburg, dated 24 October 1676" (tiếng Latinh), The Newton Project.*

**Một từ cho khoảng ở giữa.** Newton đã khởi đầu từ một cuốn sách của John Wallis, cuốn *Arithmetica infinitorum* in năm 1656. Wallis muốn tìm diện tích hình tròn. Ông tính được diện tích dưới $(1-x^2)^n$ với $n$ nguyên, nhưng hình tròn cần số mũ $\frac12$, nằm giữa $0$ và $1$. Thế là ông tìm xem giữa những giá trị đã biết phải là số nào. Cho bước ấy ông đặt ra từ interpolation, nghĩa là nội suy, và từ này còn dùng đến nay.

*Nguồn: "John Wallis", MacTutor, Đại học St Andrews.*
