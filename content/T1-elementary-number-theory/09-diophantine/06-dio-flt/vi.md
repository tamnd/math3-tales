---
title: Cái lề quá hẹp
form: 2
quote: "Người ta hỏi tôi có chứa nổi một chứng minh không. Tôi bảo, một phép cộng nhỏ thì được."
by: "Cái lề của một cuốn sách"
---

Trong nhà kho còn chỗ cho đúng một thùng nữa, thế mới rắc rối. Bác Hollakarr dựng nhà kho thành một khối lập phương, rộng chín mét, sâu chín mét, cao chín mét. Thùng nào cũng là khối lập phương, mỗi chiều một mét. Ngoài sân có hai chồng thùng, cả hai cũng là khối lập phương: một chồng cạnh sáu thùng, một chồng cạnh tám thùng. Bác khiêng hết vào kho, xếp lên, và khi ngoài sân đã trống thì sát mái vẫn còn hở một góc.

Bác không ưa chỗ hở. "Một thùng nữa," bác bảo, nhưng chẳng còn thùng nào. Thế là Oliver trèo lên, ngồi thu lu vào góc ấy, hai đầu gối chạm mang tai, và suốt buổi chiều hôm đó nhà kho đầy.

Hai hình vuông gộp lại có thể thành đúng một hình vuông. Liệu hai khối lập phương gộp lại có thành một khối lập phương được không, mà không phải nhờ đến một cậu Oliver?

## Gần đến thế

Ta đếm thùng. Chồng nhỏ có $6^3=216$, chồng lớn có $8^3=512$, cộng lại là $728$. Nhà kho chứa $9^3=729$.

![Hình 1. Hai chồng 6 · 6 · 6 và 8 · 8 · 8 thùng, và nhà kho cho 9 · 9 · 9 thùng. Còn trống một chỗ.](figs/01-vi.svg)

Rồi ta nhích lên một nấc. Hai chồng cạnh chín và cạnh mười có $729+1000=1729$ thùng, còn nhà kho cạnh mười hai chứa $1728$. Lần này một thùng phải đứng ngoài bãi cỏ. Lúc trước thiếu một, bây giờ thừa một! Oliver tin chắc rằng đâu đó giữa hai nhà kho ấy phải có một nhà kho vừa khít.

| Chồng thứ nhất | Chồng thứ hai | Nhà kho | Chuyện xảy ra |
|---:|---:|---:|---|
| 6 | 8 | 9 | trống một chỗ |
| 9 | 10 | 12 | thừa một thùng |
| 64 | 94 | 103 | thừa một thùng |
| 71 | 138 | 144 | trống một chỗ |

Nhà kho ở dòng cuối chứa gần ba triệu thùng mà chỉ lệch có một. Mà còn có vô số nhà kho chỉ lệch đúng một thùng như thế. Nhưng đó là những nhà kho khác nhau, với những chồng thùng khác nhau, và cạnh nào cũng là số mét nguyên. Một nhà kho mà lớn lên đều đều thì sức chứa của nó đi qua mọi giá trị. Còn từ hàng này sang hàng kia trong bảng, số thùng nhảy từng bước: ở đây từ thiếu một, $-1$, sang thừa một, $+1$. Không có gì bắt bước nhảy ấy phải dừng ở số $0$.

Cũng không phải là các khối lập phương không chịu gộp với nhau. Với ba chồng thì được ngay: $3^3+4^3+5^3=6^3$. Chỉ hai chồng thì không bao giờ được.

![Hình 2. Ba khối lập phương lấp đầy khối thứ tư: 27 + 64 + 125 = 216.](figs/02-vi.svg)

## Lời ghi bên lề

Pierre de Fermat là luật gia, làm toán vào những giờ rảnh. Trong một cuốn sách của Diophantus, một người Hy Lạp thời cổ, ông đọc thấy cách tách một bình phương thành hai bình phương. Vào khoảng năm 1637, ông ghi bên lề rằng với lập phương thì không bao giờ làm được, với lũy thừa bậc bốn cũng không, và với mọi lũy thừa cao hơn cũng không. Ông viết thêm rằng mình đã tìm ra một chứng minh tuyệt diệu, nhưng lề sách hẹp quá, không chứa nổi. Viết bằng ký hiệu: với mỗi số nguyên $n\geq3$, phương trình

$$x^n+y^n=z^n$$

không có nghiệm nguyên dương. Đó là **định lý cuối cùng của Fermat**. Người ta gọi là "cuối cùng" vì trong những điều ông khẳng định, đây là điều sau chót còn chưa ai chứng minh được. (Ông còn sống thêm gần ba mươi năm sau khi viết nó.)

Làm sao tin được một điều như vậy? Hãy xem các lũy thừa thưa dần ra sao.

| Số mũ | Số lũy thừa như thế đến một triệu | Hai lũy thừa cộng lại vừa khít |
|---:|---:|---|
| 2 | 1000 | $3^2+4^2=5^2$, và còn vô số nữa |
| 3 | 100 | không có |
| 4 | 31 | không có |
| 5 | 15 | không có |
| 6 | 10 | không có |

Tổng của hai lũy thừa bậc năm phải trúng vào một trong mười lăm số giữa cả triệu số. Phải may mắn lắm mới được. Nhưng chuyện may rủi không phải là chứng minh. Có vô số lũy thừa, và từ hôm chơi khối gỗ ta đã biết một nghiệm đến muộn có thể nấp sau một quãng im lặng dài. Phải có lý do, ít nhất là mỗi số mũ một lý do.

::: {.verse}
**Nhà kho**

| Khiêng chồng cạnh sáu bước vào,
| Khiêng chồng cạnh tám xếp cao phía trên.
| Nhà kho cạnh chín đầy lên,
| Góc kia còn hở một bên trống không.
| Chồng mười, chồng chín chất chồng,
| Kho đầy, thùng cuối ra đồng nằm chơi.
| Khi thừa, khi thiếu, một thôi,
| Còn vừa khít hẳn thì trời cũng thua.
:::

## Không cần nhiều số mũ đến thế

Có vô số số mũ thì có vô số việc. Cô bé Alice tìm ra cách bớt đi gần hết. Giả sử có một nghiệm với lũy thừa bậc sáu, $x^6+y^6=z^6$. Lũy thừa bậc sáu cũng là một lập phương, vì $x^6=(x^2)^3$. Vậy ta sẽ có

$$(x^2)^3+(y^2)^3=(z^2)^3,$$

tức là hai chồng lập phương lấp đầy một nhà kho lập phương. Với lập phương mà không có thì với bậc sáu cũng không có. Xong số mũ $3$ là xong luôn số mũ $6$, và cả $9$, $12$, $15$ cùng mọi bội khác của $3$. Tương tự, $4$ kéo theo $8$, $12$, $16$, còn $5$ kéo theo các bội của nó.

Còn lại những số mũ nào? Mỗi số $n\geq3$ hoặc có một ước nguyên tố lẻ, hoặc chỉ gồm toàn thừa số hai, và khi ấy nó chia hết cho $4$. Vậy chỉ cần giải quyết $4$ và các số nguyên tố lẻ. Trường hợp $4$ ta đã có từ cái cầu thang: từ một nghiệm suy ra một nghiệm nhỏ hơn, rồi lại một nghiệm nhỏ hơn nữa, mà số nguyên dương thì không thể đi xuống mãi.

![Hình 3. Các số mũ từ 3 đến 20. Ai giải quyết được 3, 4, 5 và 7 là giải quyết được mọi ô có màu. Những ô trắng còn chờ chứng minh riêng.](figs/03-vi.svg)

## Số dư nói được gì, và không nói được gì

Bây giờ đến lập phương. Hãy hỏi số dư khi chia cho $9$. Lập phương chỉ dư $0$, $1$ hoặc $8$, và chỉ dư $0$ khi cạnh là bội của $3$. Hai số dư nào cộng lại cho ra một số dư được phép?

![Hình 4. Số dư của hai lập phương và của tổng, khi chia cho 9. Ô bị gạch là số dư mà lập phương không có.](figs/04-vi.svg)

$1+1=2$ không được phép, còn $8+8$ dư $7$, cũng không được. Ô nào còn lại cũng có số $0$: ở chồng thứ nhất, ở chồng thứ hai, hoặc ở tổng. Vậy nếu hai chồng lấp đầy được một nhà kho thì một trong ba cạnh phải là bội của $3$. Ta biết được đôi điều về nghiệm dù chẳng có nghiệm nào trong tay.

Nhưng con đường này đến đây là cụt. Ở đây không phép thử số dư nào nói "không" được, bởi vì $0^3+1^3=1^3$ là đúng. Nghiệm này vô dụng với nhà kho, vì một chồng chẳng có thùng nào. Nhưng nó qua được mọi phép thử với mọi số chia, nên phép thử không đóng cửa lại được. Phải có thứ gì mạnh hơn. Với lập phương, đó lại là phép xuống thang, trong những số mới có dạng $a+b\sqrt{-3}$. Đó là công của Leonhard Euler. (Chứng minh của ông có một chỗ hở, nhưng vá được.)

## Con đường dài

Sau đó người ta đi từng số mũ một. Vào khoảng năm 1825, số $5$ được giải quyết xong, và năm 1839 Gabriel Lamé giải quyết số $7$. Nhưng số nguyên tố thì có vô số.

Vậy phải có một kế hoạch cho mọi số nguyên tố cùng một lúc, và đó chính là kế hoạch với hai mươi lăm khối gỗ của chúng ta. Lấy các số mới, rồi tách $x^p+y^p$ thành $p$ thừa số. Nếu chúng không có gì chung thì mỗi thừa số tự nó là một lũy thừa bậc $p$, và từ đó hẳn là sắp xong. Năm 1847, Lamé đứng dậy trước cử tọa ở Paris và tuyên bố mình đã làm được. Một người trong phòng hỏi xem các số mới có phân tích ra số nguyên tố theo một cách duy nhất hay không. Câu trả lời là không. Đến $p=23$ thì hỏng.

Ernst Kummer đã biết điều này từ trước, và ông có cách chữa. Hãy nghĩ đến $36=4\cdot9=6\cdot6$. Trông như có hai cách phân tích, nhưng tách nữa thì cả hai đều ra cùng những phần nhỏ, $2\cdot2\cdot3\cdot3$. Kummer làm như thế với các số mới. Ông đi xuống những phần nhỏ hơn, mà ông gọi là "số lý tưởng", và ở đó lại chỉ còn một cách. Nhờ vậy ông chứng minh được định lý cho rất nhiều số nguyên tố. Dưới $100$ chỉ có $37$, $59$ và $67$ thoát khỏi tay ông.

![Hình 5. Con đường 358 năm, vẽ đúng tỉ lệ. Có những quãng dài trống trơn.](figs/05-vi.svg)

Đoạn kết đến từ một phía mà không ai ngó tới. Giả sử có một nghiệm $a^p+b^p=c^p$. Từ những số ấy ta viết ra được một đường cong:

$$y^2=x(x-a^p)(x+b^p)$$

Hãy hình dung một cuốn danh mục đồ sộ. Trong đó ghi những đường cong loại này mà có họ hàng với một thế giới thứ hai, thế giới của các dạng môđula. (Muốn nói rõ chúng là gì thì cần cả một cuốn sách riêng.) Vào những năm 1980, Gerhard Frey nêu ý rằng đường cong làm từ một nghiệm sẽ kỳ quặc quá, không thể có tên trong danh mục, và Kenneth Ribet chứng minh được điều đó. Rồi Andrew Wiles chứng minh rằng mọi đường cong thuộc loại đang xét đều có tên trong danh mục. Hai điều ấy gộp lại thì chẳng còn lối nào. Đường cong kia không thể tồn tại, và vì thế không có nghiệm, cho mọi số $p$ ấy cùng một lúc.

![Hình 6. Bước cuối cùng diễn ra thế nào. Từ một nghiệm sinh ra một đường cong vừa phải có tên trong danh mục, vừa không thể có tên trong đó.](figs/06-vi.svg)

Wiles trình bày vào tháng Sáu năm 1993. Rồi người ta tìm thấy một chỗ hở trong một bước, và cả chứng minh treo lơ lửng ở đó hơn một năm. Mùa thu năm 1994, ông vá được chỗ ấy cùng với Richard Taylor. Năm 1995, chứng minh được in ra. Còn chính Fermat có chứng minh hay không thì không ai biết. Trong giấy tờ của ông chẳng thấy, trừ một chứng minh cho số $4$ bằng phép xuống thang. Mấy cái thùng trong kho có lẽ chẳng bận tâm.

## Ba số mũ khác nhau

Oliver còn một ý nữa. Nhà kho đâu nhất thiết phải là khối lập phương. Nếu các số mũ được phép khác nhau thì vừa khít ngay: $2^3+2^3=2^4$ và $3^3+6^3=27+216=243=3^5$.

| Phép cộng | Một số nguyên tố có mặt trong cả ba |
|---|---|
| $2^3+2^3=2^4$ | $2$ |
| $3^3+6^3=3^5$ | $3$ |
| $7^3+7^4=14^3$ | $7$ |
| $9^3+18^3=9^4$ | $3$ |

Nặn ra những phép cộng như thế không khó. Lấy hai lập phương tùy ý, chẳng hạn $1+8=9$, rồi nhân tất cả với $9^3$. Bên trái được $9^3+18^3$, bên phải được $9\cdot9^3=9^4$. Nhưng công thức này bao giờ cũng để lại một thứ chung, ở đây là số $9$. Có phép cộng nào không có số nguyên tố chung không? Lời đoán rằng không có, miễn là cả ba số mũ đều từ $3$ trở lên, gọi là **giả thuyết Beal**. Điều kiện ấy cần thật, vì $1^3+2^3=3^2$ có một bình phương trong đó, và chẳng có số nguyên tố nào chung.

Có một giải thưởng một triệu đô la cho câu trả lời. Tháng 12 năm 2026 có người công bố một chứng minh, và theo chỗ chúng tôi tìm được thì chưa tạp chí nào in. Ghi chú lịch sử cuối cùng kể những gì chúng tôi biết.

## Con đường đã đi

![Hình 7. Từ nhà kho gần đầy đến danh sách số mũ rút gọn, rồi từ đó đến một chứng minh cho tất cả.](figs/07-vi.svg)

Đến giờ ăn tối, Oliver phải trèo xuống, và chỗ trong góc lại trống. Bây giờ nó vẫn trống.

::: {.verse}
**Cái lề sách**

| Ông luật gia cầm bút
| Viết bên lề một câu:
| "Tôi chứng minh được đấy,
| Lề hẹp, viết vào đâu?"
|
| Ba trăm năm lẻ nữa,
| Giấy chất cao ngang đầu.
| Có cậu bé mười tuổi
| Đọc được, nhớ thật lâu.
|
| Lớn lên, cậu giải nốt,
| Hở một chỗ, lo phiền.
| Vá xong, trăm trang giấy,
| Lề nào chứa cho yên!
:::

Bác Hollakarr khóa cửa kho rồi đưa cho hai bạn chìa khóa xưởng mộc, nơi sợi dây, tờ giấy và mấy đồng tiền vẫn còn nằm bừa trên bàn. Trong tất cả những câu trả lời này, câu nào bạn tự tay tìm lại được?

## Bí mật toán học

> **Định lý cuối cùng của Fermat** (Wiles, Taylor và Wiles, 1995). Với mỗi số nguyên $n\geq3$, phương trình $x^n+y^n=z^n$ không có nghiệm nguyên dương.
>
> **Biết chừng ấy là đủ.** Nếu $n=mk$ thì $x^n=(x^k)^m$. Vậy một nghiệm cho $n$ sinh ra một nghiệm cho $m$. Mỗi số $n\geq3$ chia hết cho $4$ hoặc cho một số nguyên tố lẻ. Do đó định lý suy ra từ trường hợp $4$ và các trường hợp số nguyên tố lẻ.
>
> **Số dư.** Nếu $x^3+y^3=z^3$ với $x,y,z$ nguyên thì $3$ là ước của ít nhất một trong ba số $x,y,z$.
>
> **Giả thuyết Beal** (tháng 12 năm 2026 có người công bố một chứng minh, và theo chỗ chúng tôi tìm được thì chưa tạp chí nào in). Nếu $x^i+y^j=z^k$ với các số nguyên dương và $i,j,k\geq3$ thì có một số nguyên tố là ước của cả $x$, $y$ và $z$.

Cách đọc các ký hiệu: $n=mk$ nghĩa là $n$ là tích của $m$ và $k$. "Giả thuyết" là một lời đoán có căn cứ. Trường hợp $4$ đã được chứng minh bằng cái cầu thang. Còn các số nguyên tố lẻ thì ta tin theo cuốn sách tra cứu và các bài báo năm 1995.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định lý cuối cùng của Fermat | Một góc trống trong nhà kho | Từ số mũ $3$ trở lên, hai lũy thừa cùng bậc không bao giờ cộng lại thành một lũy thừa cùng bậc |
| Lần suýt trúng | Thiếu một thùng, thừa một thùng | Thấy rằng suýt được chưa phải là chứng minh |
| Số mũ $4$ và số nguyên tố lẻ | Bậc sáu cũng là lập phương | Bớt được phần lớn công việc |
| $0+1=1$ | Một chồng không có thùng nào | Hiểu vì sao số dư không kết thúc được chuyện này |
| Số lý tưởng | Những phần nhỏ nằm dưới hai cách phân tích | Chữa lại sự phân tích duy nhất |
| Đường cong không thể có | Một cái tên vắng trong danh mục | Một chứng minh cho mọi số mũ |
| Giả thuyết Beal | Phép cộng nặn ra đều có số nguyên tố chung | Tháng 12 năm 2026 có người công bố một chứng minh, và theo chỗ chúng tôi tìm được thì chưa tạp chí nào in |

## Thử nghĩ xem

1. Với $n=7$ không có nghiệm. Chỉ riêng điều đó đã giải quyết xong những số mũ nào khác đến $40$?
2. Hãy tự nặn một phép cộng: bắt đầu từ $1^3+3^3=28$. Bạn nhân với gì, và được gì?
3. Có người bảo $x=y=z=0$ thỏa mãn mọi phương trình $x^n+y^n=z^n$, vậy Fermat sai. Bạn trả lời thế nào?

::: {.answers}
**Lời giải.** 1. Các bội của $7$: $14$, $21$, $28$ và $35$. 2. Nhân với $28^3$. Khi đó $28^3+84^3=28^4$, và $2$ với $7$ có mặt trong cả ba số. 3. Định lý nói về số nguyên dương, mà $0$ không phải số dương. Dùng số $0$ thì dễ quá: $0^n+1^n=1^n$ cũng đúng. Một chồng không có thùng nào thì đâu phải là chồng.
:::

## Ghi chú lịch sử

**Nhờ có người con trai.** Fermat hầu như không công bố gì. Sau khi ông mất năm 1665, bạn bè lo rằng công trình của ông sẽ thất lạc, và con trai ông là Samuel đi gom thư từ, giấy tờ cùng những lời ghi trong sách của cha. Nhờ thế mà cái lề sách ấy được biết đến. Fermat viết rằng ông đã tìm ra một chứng minh "thật tuyệt diệu, nhưng lề sách này không đủ rộng để chứa". Trong toàn bộ giấy tờ của ông chỉ có đúng một chứng minh. Đó là một phép xuống thang, và trường hợp $4$ suy ra từ đó.

*Nguồn: MacTutor History of Mathematics, bài về định lý cuối cùng của Fermat; T. Heath, "Diophantus of Alexandria", in lần thứ hai, Cambridge 1910, chú thích cho quyển II, bài toán 8.*

**Ngày 1 tháng 3 năm 1847.** Hôm ấy, Gabriel Lamé báo với Viện Hàn lâm ở Paris rằng ông đã chứng minh định lý cho mọi số mũ. Joseph Liouville đứng lên và ngờ rằng các số mới chưa chắc chỉ có một cách phân tích. Suốt mấy tuần, người ta cố chứng minh là chỉ có một. Ngày 24 tháng 5, một lá thư của Kummer từ Breslau được đọc lên: ba năm trước ông đã chỉ ra là không phải thế, và ông có các số lý tưởng để bù vào. Câu hỏi làm đổ chứng minh của Lamé cũng chính là câu ta đã hỏi về $\sqrt{-26}$.

*Nguồn: MacTutor History of Mathematics, bài về định lý cuối cùng của Fermat và bài về Ernst Eduard Kummer.*

**Cậu bé trong thư viện.** Andrew Wiles lên mười khi cậu tìm thấy ở thư viện công cộng một cuốn sách viết về bài toán này. "Đây là một bài toán mà tôi, một đứa trẻ mười tuổi, hiểu được, vậy mà không nhà toán học lớn nào trước đó giải nổi," về sau ông kể lại. Cậu bắt tay vào giải ngay. Chứng minh hoàn thành năm 1994 và được in năm 1995. Nó đến từ một ngành toán học chưa hề có vào lúc lời ghi bên lề được viết ra.

*Nguồn: MacTutor History of Mathematics, bài về Andrew John Wiles; A. Wiles, "Modular elliptic curves and Fermat's Last Theorem", Annals of Mathematics 141 (1995).*

**Giải thưởng dành cho người kiên nhẫn (tính đến ngày 31 tháng 12 năm 2026).** Giả thuyết Beal được công bố năm 1997, kèm một giải thưởng nay là một triệu đô la. Thể lệ đòi một chứng minh đã được tạp chí bình duyệt và in ra, rồi thêm hai năm nữa để giới toán học thừa nhận. Ngày 14 tháng 12 năm 2026, công ty OpenAI đưa lên mạng một bài viết công bố một chứng minh. Đi kèm là một chứng minh thứ hai, khác với chứng minh trong bài, viết cho chương trình kiểm tra Lean. Andrew Sutherland ở viện MIT đã cho chạy lại việc kiểm tra chứng minh thứ hai, và nó qua được. Ông nói thêm rằng kiểm tra như thế chưa cho biết các mệnh đề được kiểm tra có đúng là điều các bài viết khẳng định hay không. Chúng tôi chưa tìm thấy tạp chí nào đã in một chứng minh. Ai muốn chơi với ba số mũ khác nhau thì cần cái lề rộng hơn và một trái tim bình thản.

*Nguồn: thể lệ Giải thưởng Beal của Hội Toán học Hoa Kỳ, theo bản in lại trên madan.org.il; OpenAI, "Beal's conjecture and primes of order three", bản thảo trên GitHub, ngày 14 tháng 12 năm 2026; A. V. Sutherland, "Verification files for Lean proofs of Beal's conjecture and Fermat's Last Theorem", MIT, ngày 15 tháng 12 năm 2026; P. Hall, "AI solves the Beal conjecture, a difficult generalization of Fermat's last theorem", Scientific American, ngày 23 tháng 12 năm 2026.*
