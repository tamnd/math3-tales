---
title: Ngọn đồi trong tách trà
form: 2
quote: "Tôi chưa bao giờ rót sai tách nào. Chỉ có tách sai với tôi, chừng tám mililít."
by: "Bà chủ quán trà, tay còn cầm ấm"
---

Giáo sư Abel đi đâu cũng mang theo một chiếc cốc đong, nên chưa ai kịp uống thì ông đã đong xong cả ba tách trà. Chúng chứa 207, 196 và 189 mililít. Bà chủ quán nói bà rót 200, xưa nay vẫn rót 200, và cũng chưa bao giờ cố ý làm đổ giọt nào.

Người ta mời bà rót tiếp. Suốt một tuần, tách trà nào cũng phải ghé qua cốc đong rồi mới đến tay khách, và đến cuối tuần thì trà thoang thoảng mùi hình học. Thế là có một nghìn con số. Oliver biết chắc sẽ thấy gì. Người lúc nào cũng định rót 200 thì phần lớn các tách phải là 200, cậu bảo, còn lại là tai nạn.

![Hình 1. Ba tách trà định rót bằng nhau, và lời của chiếc cốc đong.](figs/01-vi.svg)

## Một nghìn tách trà

Chỉ có 47 tách chứa 200 mililít, tính tròn đến từng mililít. 953 tách kia thì không. Vậy mà danh sách chẳng lộn xộn chút nào. Hãy xếp các tách vào từng nhóm rộng 8 mililít. (Danh sách này do máy tính tạo ra, số khởi đầu là 5. Hàng cuối là lời của đường cong trong chuyện này, ta sẽ đến đó sau.)

| Mililít | dưới 184 | 184 đến 192 | 192 đến 200 | 200 đến 208 | 208 đến 216 | trên 216 |
|---|---:|---:|---:|---:|---:|---:|
| Số tách trong danh sách | 31 | 139 | 320 | 364 | 119 | 27 |
| Theo đường cong | 23 | 136 | 341 | 341 | 136 | 23 |

Không có lượng trà nào là thường gặp, nhưng những lượng gần 200 gặp nhiều hơn những lượng ở xa. Rót thừa và rót thiếu xảy ra ngang nhau. Còn ra thật xa thì hầu như chẳng có tách nào.

![Hình 2. Một nghìn tách trà vẽ thành các cột. Diện tích một cột là phần số tách nằm trong đó. Đường cong là ngọn đồi của câu chuyện này.](figs/02-vi.svg)

Nếu chia nhóm hẹp hơn và rót nhiều tách hơn, các bậc sẽ tan đi thành một ngọn đồi trơn. Phân phối này tên là **phân phối chuẩn**. Người ta dùng nó cho sai số khi đo và cho nhiều chuyện khác nữa, và chỉ cần hai con số là viết ra được: đồi đứng ở đâu, và đồi rộng bao nhiêu. Ở đây kỳ vọng là $\mu=200$ và độ lệch chuẩn là $\sigma=8$, đọc là "muy" và "xích-ma".

::: {.verse}
**Nghìn tách trà**

| Rót bằng mắt, rót nghìn lần,
| Tách nào cũng muốn một phần như nhau.
| Tách vơi đứng trước, đầy sau,
| Xếp theo từng cỡ, rất mau thành đồi.
| Đỉnh là điều đã ngỏ lời,
| Bề ngang là chuyện tay người khẽ lay.
| Hai con số ấy trong tay,
| Nghìn sau có rót vẫn ngay đồi này.
:::

## Một ngọn đồi cho mọi tách trà

Trước hết hãy nhìn ngọn đồi đơn giản nhất. Đừng đếm mililít. Hãy đếm xem tách trà cách kỳ vọng bao nhiêu độ lệch chuẩn. Tách 208 ở bên phải một bước, tách 184 ở bên trái hai bước. Nói chung

$$Z=\frac{X-\mu}{\sigma}.$$

Ngọn đồi của $Z$ đứng ngay trên số 0, và độ cao của đồi tại điểm $z$ là

$$\varphi(z)=\frac1{\sqrt{2\pi}}\,e^{-z^2/2}.$$

Công thức trông lạ mắt, nhưng tháo rời ra thì dễ hiểu. Bình phương $z^2$ làm cho hai bên trái phải như nhau. Dấu trừ khiến đường cong xuống ở cả hai phía, lúc đầu chậm, sau nhanh, rồi sát mặt đất đến mức mắt không còn thấy khe hở. Với $z=0,1,2,3,4$, phần $e^{-z^2/2}$ bằng $1$; $0{,}6065$; $0{,}1353$; $0{,}0111$ và $0{,}0003$. Con số đứng trước chỉ có một việc: làm cho cả diện tích bằng 1. Đặt lên mỗi số nguyên một tấm ván rộng 1 thì các tấm ván có diện tích $1+2\,(0{,}6065+0{,}1353+0{,}0111+0{,}0003)=2{,}5064$. Diện tích đúng dưới đường cong là $\sqrt{2\pi}\approx2{,}5066$, ta học điều này ở tập N1, và vì thế phải chia cho số ấy.

| Số bước tính từ kỳ vọng | 0 | 1 | 1,25 | 1,5 | 2 | 2,5 | 3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Độ cao của đồi | 0,399 | 0,242 | 0,183 | 0,130 | 0,054 | 0,018 | 0,004 |
| Diện tích bên trái | 0,5000 | 0,8413 | 0,8944 | 0,9332 | 0,9772 | 0,9938 | 0,9987 |

Hàng cuối mới là hàng cần dùng, vì xác suất là diện tích. Ở bước thứ hai, diện tích bên trái là $0{,}9772$, nên bên phải còn $0{,}0228$, và phía bên kia cũng còn bấy nhiêu. Vậy từ hai bước bên trái đến hai bước bên phải có $1-2\cdot0{,}0228=0{,}954$. Cũng cách ấy cho ta ba con số mà nhiều người thuộc lòng. Trong 1000 tách, chừng 683 tách nằm trong vòng một độ lệch chuẩn, 954 tách trong vòng hai và 997 tách trong vòng ba. Trong danh sách là 684, 942 và 998.

![Hình 3. Ngọn đồi của Z. Trong 1000 tách, chừng 683 tách cách kỳ vọng không quá một bước, 954 tách không quá hai và 997 tách không quá ba.](figs/03-vi.svg)

Vậy độ lệch chuẩn không phải là sai số lớn nhất. Khoảng một phần ba số tách còn ở xa hơn thế. Đó là chỗ ngọn đồi đổi chiều cong: từ một bước bên trái đến một bước bên phải thì đồi khum như mái vòm, ra ngoài thì võng như chân cầu trượt.

## Dời đi, kéo giãn ra

Muốn từ $Z$ trở về với tách trà thì nhân 8 rồi cộng 200. Cộng thêm một số thì đồi dời chỗ mà vẫn giữ dáng. Nhân với $\sigma$ thì đồi rộng ra $\sigma$ lần. Diện tích phải vẫn là 1, nên đồi cũng thấp đi $\sigma$ lần. Ngọn đồi của các tách trà có độ cao

$$\frac1{\sigma}\,\varphi\!\left(\frac{x-\mu}\sigma\right)=\frac1{\sigma\sqrt{2\pi}}\,e^{-\frac{(x-\mu)^2}{2\sigma^2}}.$$

Người ta viết $X\sim N(\mu;\ \sigma^2)$. Hãy cẩn thận: con số thứ hai là phương sai, tức bình phương của độ lệch chuẩn. Các tách trà là $N(200;\ 64)$. Ai viết $N(200;\ 8)$ là đã hứa một bàn tay có độ lệch chuẩn $\sqrt8\approx2{,}8$, mà trong quán chẳng ai có bàn tay như thế.

![Hình 4. Ba ngọn đồi cùng diện tích. Số thứ nhất dời đồi đi. Số thứ hai làm đồi rộng và thấp, hoặc hẹp và cao.](figs/04-vi.svg)

Quy tắc ấy dùng được ở mọi nơi. Tách không nặng 150 gam, một mililít trà nặng chừng một gam, nên các tách đầy trà có ngọn đồi với kỳ vọng 350, còn độ lệch chuẩn vẫn là 8. Nếu đếm bằng thìa 5 mililít thì đồi có kỳ vọng 40 và độ lệch chuẩn 1,6.

## Ông khách mặc quần mới giặt

Tách của quán chứa được 220 mililít. Một ông khách mặc quần mới giặt muốn biết bao lâu thì trà tràn một lần. Chuyện này không cần bảng mới. Miệng tách cao hơn kỳ vọng 20 mililít, tức là $\frac{20}8=2{,}5$ bước. Bảng của $Z$ cho biết $0{,}9938$ diện tích nằm bên trái $2{,}5$. Vậy còn lại $0{,}0062$, chừng 6 tách trong 1000. Trong danh sách có 7 tách.

Một ông khách khác thấy mình bị thiệt nếu tách chưa được 190. Đó là $1{,}25$ bước ở bên trái kỳ vọng, và vì hai bên như nhau, xác suất cũng bằng xác suất vượt quá $1{,}25$ bước ở bên phải. Bảng ghi $0{,}8944$ ở chỗ ấy, nên đáp số là $0{,}1056$, chừng 106 tách trong 1000. Trong danh sách có 119.

Thế bảng ấy từ đâu ra? Với phân phối đều và phân phối mũ, diện tích có công thức ngắn. Với ngọn đồi thì không: không một biểu thức nào ghép từ lũy thừa, căn, số $e$, lôgarit và các hàm lượng giác cho được diện tích ấy. Đó là một định lý, ở đây ta tạm tin. Nhưng không có công thức thì vẫn tính được diện tích. Lấy đoạn từ 0 đến 1, đặt lên đó một parabol gặp đường cong ở $0$, $\frac12$ và $1$. Diện tích dưới một parabol ta đã biết từ tập N1: một phần sáu của tổng gồm độ cao đầu, bốn lần độ cao giữa và độ cao cuối.

$$\frac{0{,}3989+4\cdot0{,}3521+0{,}2420}6\approx0{,}342.$$

Giá trị đúng bắt đầu bằng $0{,}341$. Dùng hai parabol ngắn hơn thì được đúng ba chữ số ấy, và cứ làm tiếp thì muốn bao nhiêu chữ số cũng có. Cộng thêm $0{,}5$ ở bên trái số 0, thế là bảng bắt đầu đầy lên.

![Hình 5. Một parabol đi qua ba điểm của ngọn đồi. Diện tích của parabol dễ tính, mà mắt thường khó thấy chỗ khác nhau.](figs/05-vi.svg)

## Khi không phải là đồi

Một buổi chiều, Oliver rót xen kẽ với bà chủ quán, cứ hai tách thì một tách của cậu, và cậu chỉ rót 150 vì sợ tràn. Tay cậu cũng vững như tay bà. Trung bình của buổi ấy là 175, độ lệch chuẩn chừng 26. Một ngọn đồi với hai con số này nói rằng trong 1000 tách có chừng 151 tách từ 170 đến 180. Thực ra chỉ có chừng 6. Buổi ấy có hai ngọn đồi, ở giữa là thung lũng, và trung bình rơi đúng vào thung lũng.

![Hình 6. Một buổi chiều có hai người rót. Ngọn đồi nét đứt có đúng kỳ vọng, đúng độ lệch chuẩn, và sai gần như ở khắp nơi.](figs/06-vi.svg)

Vậy hai con số chỉ quyết định được ngọn đồi khi đó *đúng là* một ngọn đồi. Trước hết phải nhìn danh sách đã. Phân phối nào có độ lệch chuẩn cũng giữ được lời hứa ở Chương 4: ít nhất $\frac89\approx0{,}89$ số giá trị nằm trong vòng ba độ lệch chuẩn. Còn $0{,}997$ là đọc từ ngọn đồi, không có đồi thì chẳng ai hứa. Chữ "chuẩn" cũng chỉ là một cái tên. Ấm nước và ngọn đèn theo phân phối khác, và chúng chẳng có gì lệch lạc cả.

Ngay với các tách của bà chủ quán, ngọn đồi là một bức vẽ rất giống chứ chưa phải là chính các tách trà. Đường cong không bao giờ chạm đất, kể cả ở nơi tách trà chứa ít hơn 0 mililít. Nơi ấy cách kỳ vọng 25 bước, và diện tích phía ngoài bắt đầu bằng 137 chữ số 0 sau dấu phẩy. Bà chủ quán nói thế thì bà chịu được.

Vì sao lại đúng là đường cong này mà không phải một đường khác? Một tách trà sai đi do nhiều nguyên nhân nhỏ cùng lúc: ấm nặng, hơi nước, một câu nói từ bàn bên. Nguyên nhân nào cũng đẩy tay đi một chút, và chúng không biết gì về nhau. Vì sao tổng của nhiều cú đẩy như thế lại đến rất gần ngọn đồi này, và khi nào thì như vậy, đó là chuyện của Chương 11.

## Con đường đã đi

![Hình 7. Từ ba tách trà đến một bảng số cho mọi ngọn đồi.](figs/07-vi.svg)

::: {.verse}
**Một ngọn đồi cho tất cả**

| Trừ đi số trung bình,
| Rồi chia cho độ lệch,
| Đồi hẹp hay đồi rộng
| Cũng một dáng một hình.
|
| Một bước sang hai phía,
| Hai phần ba ở trong.
| Hai bước, hai mươi tách
| Một tách nằm ngoài vòng.
|
| Ba bước, trong nghìn tách
| Chỉ ba tách bên ngoài.
| Đường cong còn đi mãi,
| Thấp dần và rất dài.
:::

Sáng hôm sau, cốc đong được cất đi và trà lại là trà. Bà chủ quán lấy chiếc ấm lớn xuống. Sáng nào cũng phải có đủ năm người khách bà mới đặt ấm này lên bếp, ít hơn thì không bõ củi.

Trong quán chưa có ai. Khách đến tình cờ như tai nạn đến với ngọn đèn, nên thời gian đợi người đầu tiên có phân phối nào thì ta đã biết. Nhưng bao lâu nữa thì người thứ năm bước vào?

## Bí mật toán học

> **Phân phối chuẩn tắc:** $Z\sim N(0;\ 1)$ có mật độ $\varphi(z)=\frac1{\sqrt{2\pi}}e^{-z^2/2}$. Kỳ vọng bằng 0 và phương sai bằng 1. Diện tích bên trái $z$ được ký hiệu là $\Phi(z)=\mathbb P(Z\le z)$.
>
> **Phân phối chuẩn:** $X\sim N(\mu;\ \sigma^2)$ nghĩa là $X=\mu+\sigma Z$ với $\sigma>0$. Kỳ vọng là $\mu$, phương sai là $\sigma^2$, và $\mathbb P(X\le x)=\Phi\left(\frac{x-\mu}\sigma\right)$.
>
> **Dời và kéo giãn:** nếu $X\sim N(\mu;\ \sigma^2)$ và $a\ne0$ thì $aX+b\sim N(a\mu+b;\ a^2\sigma^2)$.
>
> **Ba con số:** xác suất để cách kỳ vọng không quá 1, 2 và 3 độ lệch chuẩn là chừng $0{,}683$; $0{,}954$ và $0{,}997$.

Ký hiệu $\Phi$, đọc là "phi hoa", là tên mới của hàng "Diện tích bên trái" trong bảng. Vì hai bên như nhau, $\Phi(-z)=1-\Phi(z)$, nên chỉ cần bảng cho $z$ dương. Còn việc phương sai của $Z$ bằng đúng 1 thì cần một tích phân mà ta bỏ qua ở đây.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân phối chuẩn | Một nghìn tách trà đều định rót 200 | Mô tả sai số khi đo |
| Kỳ vọng và độ lệch chuẩn | Chỗ đồi đứng và chỗ đồi đổi chiều cong | Hai con số quyết định cả ngọn đồi |
| Đếm bằng bước, $Z$ | Miệng tách ở cách 2,5 bước | Một bảng số cho mọi ngọn đồi |
| 683, 954, 997 | Ba dải màu | Ước chừng nhanh, không cần bảng |
| Diện tích không có công thức | Parabol đặt lên ba điểm | Tính ra bảng số |
| Hai ngọn đồi | Oliver rót xen kẽ với bà chủ quán | Nhìn danh sách trước khi tin vào hai con số |

## Thử nghĩ xem

1. Trong 1000 tách có bao nhiêu tách chưa đến 188 mililít?
2. Bà chủ quán quyết định rót trung bình 204 để ít khách phàn nàn hơn. Tay bà vẫn như cũ. Ở miệng tách sẽ có chuyện gì?
3. Một người bạn nói: trong vòng một độ lệch chuẩn có chừng 683 tách trên 1000, vậy trong vòng hai phải có gấp đôi. Sai ở đâu?

::: {.answers}
**Lời giải.** 1. Đó là $\frac{12}8=1{,}5$ bước ở bên trái kỳ vọng. Bảng ghi $0{,}9332$ tại $1{,}5$, còn lại $0{,}0668$, chừng 67 tách. 2. Bây giờ miệng tách chỉ cao hơn kỳ vọng 16 mililít, tức 2 bước. Bên phải còn $1-0{,}9772=0{,}0228$, chừng 23 tách trong 1000 thay vì 6. Đồi chỉ dời đi một chút mà phần ngoài xa thay đổi gấp mấy lần. 3. Gấp đôi 683 thì quá 1000 rồi. Càng ra ngoài đồi càng thấp, nên bước thứ hai ở cả hai bên chỉ thêm được chừng 271 tách.
:::

## Ghi chú lịch sử

**Tập sách mỏng năm 1733.** Abraham de Moivre muốn tính xem gieo đồng tiền thật nhiều lần thì có bao nhiêu mặt ngửa. Trong một tập sách mỏng viết bằng tiếng Latinh, đề ngày 13 tháng 11 năm 1733, ông công bố ngọn đồi này như một cách tính gần đúng cho những phép đếm ấy. Ông cũng đã gặp con số mà nay ta gọi là độ lệch chuẩn, nhưng không đặt tên cho nó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Abraham de Moivre", MacTutor History of Mathematics.*

**Ai gọi nó là "normal"?** Tiếng Anh gọi phân phối này là "normal", nghĩa thường ngày là "bình thường". Charles Peirce dùng chữ ấy năm 1873, Wilhelm Lexis và Francis Galton năm 1877. Năm 1889 Galton đặt tên một chương sách là "Normal Variability" mà không giải thích vì sao chọn chữ này. Năm 1894 Karl Pearson viết rằng từ đây đến hết bài báo, ông sẽ gọi đường cong ấy là "a normal curve". Bài báo hết từ lâu, còn cái tên thì ở lại.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (N)", MacTutor.*
