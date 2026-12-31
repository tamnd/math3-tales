---
title: Một khoảnh khắc không nặng gì
form: 2
quote: "Phòng này nhìn ra cảnh rất đẹp. Chúng tôi nghe cửa sổ kể thế."
by: "Tấm thẻ trên cửa căn phòng tốt nhất của khách sạn ông Bodmur"
---

Khách sạn của ông Bodmur có một căn phòng nhìn ra cảnh đẹp, và suốt ba mươi năm nay giường trong đó ngày nào cũng được thay ga mới mà chưa có ai nằm. Căn phòng ấy là giải thưởng. Tối nào cái ấm trong bếp cũng reo đúng một lần, vào một lúc nào đó giữa tám giờ và chín giờ, trước tiếng cồng. Ai ghi trước vào tấm thẻ rằng ấm sẽ reo vào khoảnh khắc nào, và ghi đúng y như thế, thì được dọn vào ở.

Khách trọ mê trò này lắm. Thẻ bỏ vào một cái lọ đựng mứt cũ cạnh bếp lò. Đến chín giờ ông Bodmur lấy ra đọc, buồn bã lắc đầu rồi đưa cho đầu bếp nhóm lửa.

"Ba mươi năm thì cũng phải có người gặp may chứ ạ," cậu Oliver nói.

Ông Bodmur cho rằng chuyện này không liên quan đến may rủi. Còn liên quan đến cái gì thì ông chịu.

## Một giờ trên dải ruy băng

Nếu lập tờ khai cho tối nay thì mỗi khoảnh khắc giữa tám giờ và chín giờ là một kết quả. Alice lấy một dải ruy băng dài $1$, ghi *tám giờ* ở đầu bên trái, *chín giờ* ở đầu bên phải, vậy là cái ấm có cả một dải ruy băng để reo. Tiếp theo phải có lý do cho các phần nặng. Cô hỏi khắp bếp, và chưa ai từng thấy cái ấm chuộng phần nào của giờ ấy hơn phần khác. Thế là cô viết ra điều mình giả sử: *hai quãng dài bằng nhau thì có xác suất bằng nhau.*

Một câu ấy làm gần hết mọi việc. Hãy cắt dải ruy băng thành sáu mươi quãng bằng nhau, mỗi quãng một phút. Chúng xung khắc từng đôi, chúng lấp đầy cả giờ, và chúng như nhau, vậy mỗi quãng có xác suất $\tfrac1{60}$. Mười bảy quãng thì được $\tfrac{17}{60}$. Quãng nào có độ dài là phân số cũng tính được như vậy. Còn nếu độ dài không phải là phân số, chẳng hạn $\sqrt{0{,}5}$? Số này nằm giữa $0{,}707$ và $0{,}708$. Vậy quãng ấy chứa một quãng có xác suất $0{,}707$ và nằm gọn trong một quãng có xác suất $0{,}708$. Ta lấy những phân số sát hơn nữa, muốn kẹp chặt đến đâu cũng được. Chỉ một số lọt qua, và đó là chính độ dài. **Xác suất của một quãng là độ dài của nó.**

Oliver đem ra dùng ngay. Tối nay cậu phải bưng đĩa, nên sẽ có mặt trong bếp từ $8$ giờ $06$ đến $8$ giờ $18$, từ $8$ giờ $33$ đến $8$ giờ $36$ và từ $8$ giờ $48$ đến $8$ giờ $57$. Xác suất để chính tai cậu nghe ấm reo là bao nhiêu? Ba lần vào bếp không chồng lên nhau nên cứ việc cộng: $12+3+9$ phút, tất cả là $24$ phút trong $60$ phút. Xác suất là $0{,}4$.

![Hình 1. Một giờ vẽ thành dải ruy băng. Oliver có mặt trong bếp ở những quãng màu xanh, gộp lại dài 0,4.](figs/01-vi.svg)

## Những tấm thẻ trong lọ mứt

Bà khách phòng $19$ lần nào cũng ghi *8 giờ 23*. Nếu bà muốn nói cả phút ấy thì tấm thẻ không tệ chút nào. Cứ khoảng sáu mươi tối thì trúng một tối, và ba mươi năm qua hẳn bà đã được ngủ giường đẹp chừng $180$ đêm. Nhưng luật chơi ghi là *đúng y như thế*. Càng hiểu mấy chữ này cho nghiêm thì bà còn lại gì?

| Tấm thẻ muốn nói | Dài bao nhiêu | Xác suất |
|---|---|---:|
| 8 giờ 23, sớm muộn 3 phút cũng được | 6 phút | 1/10 |
| 8 giờ 23, sớm muộn 18 giây cũng được | 36 giây | 1/100 |
| 8 giờ 23, sớm muộn 1,8 giây cũng được | 3,6 giây | 1/1000 |
| đúng khoảnh khắc 8 giờ 23 | 0 | 0 |

Khoảnh khắc ấy nằm trong mọi quãng ở các hàng trên. Vậy xác suất của nó không quá $\tfrac1{10}$, không quá $\tfrac1{100}$, không quá $\tfrac1{1000}$, và nhỏ hơn độ dài của bất kỳ quãng nào vẽ quanh nó. Chỉ có $0$ mới nhỏ đến thế. Mà lỗi không phải của riêng $8$ giờ $23$. Khoảnh khắc nào trong giờ ấy cũng có xác suất $0$.

![Hình 2. Bốn lần nhìn cùng một khoảnh khắc, lần sau phóng to gấp mười lần trước. Quãng vẽ quanh nó lúc nào cũng có độ dài, còn chính nó thì không.](figs/02-vi.svg)

Tám giờ rưỡi thuộc nửa giờ đầu hay nửa giờ sau? Để bên nào cũng được. Hai đầu của một quãng chẳng nặng gì.

Oliver đã gặp chuyện này rồi, hồi nói về những đêm tung đồng xu của người khuân hành lý. Xác suất $0$ không cấm điều gì xảy ra. Ấm *sẽ* reo, và lúc ấy có một việc xảy ra mà xác suất của nó là $0$. Nhưng cậu sực nhớ tới tấm bảng treo chìa khóa, và cậu nhíu mày. Tấm bảng mà chìa nào cũng nặng $0$ thì cả bảng nặng $0$. Vậy một giờ mà khoảnh khắc nào cũng nặng $0$, sao cả giờ lại không nặng $0$?

"Vì có treo hết lên bảng được đâu," Alice nói chậm rãi. Điều luật thứ ba cộng dọc theo một *danh sách*. Giả sử có người ghi được mọi khoảnh khắc trong giờ ấy thành danh sách, thứ nhất, thứ nhì, thứ ba, thì điều luật sẽ nói đúng: $0+0+0+\cdots=0$, và cái ấm sẽ không reo. Nhưng ấm có reo. Vậy không có danh sách nào như thế cả. Các khoảnh khắc nhiều quá, giống như những đêm không xếp nổi vào cuốn sổ của ông Bodmur. Điều luật thứ ba chỉ nói về danh sách, còn về cả giờ thì nó không nói gì.

## Mọi tấm thẻ có thể viết

Nếu là tại có quá nhiều khoảnh khắc, thì thử lấy một đám thật đông mà vẫn xếp được thành danh sách xem sao? Oliver chọn mọi khoảnh khắc là phân số của một giờ: một nửa, các phần ba, các phần tư, $\tfrac{17}{60}$ và tiếp tục như vậy. Chúng ở khắp nơi. Trong quãng nào cũng có vô số phân số, dù quãng ấy ngắn hơn một cái chớp mắt. Trông như chúng phủ kín dải ruy băng, và Oliver đoán chúng nặng ít nhất một nửa, có khi nặng bằng cả giờ.

![Hình 3. Mọi phân số có mẫu số đến 12, mẫu số càng nhỏ thì vạch càng cao. Thêm mỗi mẫu số, dải ruy băng lại đông hơn.](figs/03-vi.svg)

Nhưng ta ghi được chúng lần lượt, theo mẫu số trước, theo độ lớn sau, cái nào có rồi thì bỏ qua. Mẫu số $1$ cho ta $0$ và $1$, tức là hai đầu của giờ ấy. Không phân số nào bị sót: $\tfrac{17}{60}$ sẽ có mặt khi đến lượt mẫu số $60$.

| Vị trí trong danh sách | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Phần của một giờ | 0 | 1 | 1/2 | 1/3 | 2/3 | 1/4 | 3/4 |
| Trên đồng hồ | 8:00 | 9:00 | 8:30 | 8:20 | 8:40 | 8:15 | 8:45 |
| Xác suất | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Đã có danh sách thì điều luật thứ ba lên tiếng, và nó nói $0$. Tất cả các phân số gộp lại chẳng nặng gì, dù chúng có mặt ở khắp nơi. Hầu chắc chắn ấm reo vào một khoảnh khắc không phải là phân số nào của giờ ấy.

Ông Bodmur ngồi phịch xuống thùng than. Khách thì viết được gì lên thẻ? Viết giờ, phút, giây, có khi thêm vài chữ số đằng sau, rồi thế nào cũng đến lúc phải nộp thẻ. Số ấy bao giờ cũng là một phân số của một giờ. Vậy bà khách phòng $19$ có xác suất $0$, và ai cũng thế. Chưa hết: giả sử mọi vị khách trong khách sạn vô hạn của ông đều nộp thẻ, phòng $1$, phòng $2$, phòng $3$ và cứ thế, và cả khách sạn chỉ cần trúng *một* tấm thôi, thì xác suất ấy vẫn là $0$.

"Ba mươi năm nay," ông nói, "tôi thay ga trải giường cho một tập hợp có độ dài bằng không."

::: {.verse}
**Hỏi chuyện cái ấm**

| *Ấm ơi, tám rưỡi reo chăng?*
| *Đúng y tám rưỡi thì bằng số 0.*
| *Hai mươi phút đủ yên lòng?*
| *Một phần ba đấy, cứ trông cứ chờ.*
| Nói rồi, ấm chẳng hẹn giờ,
| Reo vang một chấm, ai ngờ trúng đâu.
:::

## Cây kim trên sàn

Còn một câu hỏi nữa, rơi ra từ hộp kim chỉ. Đầu bếp đánh rơi một cây kim. Sàn bếp lát ván, mỗi tấm rộng hai đốt ngón tay, còn cây kim dài một đốt. *Nếu kim rơi ngẫu nhiên thì xác suất để kim nằm vắt qua khe giữa hai tấm ván là bao nhiêu?*

Có hai điều quyết định. Thứ nhất là điểm giữa của kim cách khe gần nhất bao xa. Đó là một số từ $0$ đến $1$ đốt, và Alice và Oliver đều đồng ý rằng các quãng dài bằng nhau thì như nhau. Thứ hai là kim vươn ngang tấm ván được bao nhiêu. Hình 4 gọi đó là *bề ngang chiếm*. Kim nằm dọc theo ván thì bề ngang chiếm là $0$, nằm ngang hẳn thì là $1$ đốt. Kim cắt khe nếu điểm giữa cách khe không quá một nửa bề ngang chiếm.

![Hình 4. Hai cây kim trên sàn. Cây bên trái có điểm giữa cách khe chưa đến một nửa bề ngang chiếm, nên kim cắt khe.](figs/04-vi.svg)

Nhưng ở điều thứ hai thì cái gì như nhau? Alice nói: *mọi hướng như nhau*, tức là góc giữa kim và khe là một góc bất kỳ từ $0$ đến $90$ độ. Oliver nói: *mọi bề ngang chiếm như nhau*, từ $0$ đến $1$ đốt. Cả hai đều giả sử rằng vị trí và hướng không ảnh hưởng gì đến nhau, và cả hai đều gọi thế là *ngẫu nhiên*. Hai bạn nhờ máy tính thả mười nghìn cây kim theo mỗi cách.

| Của ai | Cái gì như nhau | Số lần cắt khe trong 10 000 lần | Xác suất |
|---|---|---:|---:|
| Alice | mọi góc | 3220 | 1/π, chừng 0,318 |
| Oliver | mọi bề ngang chiếm | 2505 | 1/4 |

Các số ngẫu nhiên của máy bắt đầu từ số khởi động $7$. Cột cuối thì tính bằng diện tích, như với chiếc đĩa trên khay trà của ông hải quan. Mỗi lần thả là một điểm trong hình chữ nhật: từ trái sang phải cho biết kim nằm thế nào, còn độ cao là khoảng cách đến khe. Kim cắt khe nếu điểm ấy nằm dưới đường vẽ ở mức một nửa bề ngang chiếm. Theo cách của Oliver, phần ấy là một hình tam giác, bằng một phần tư hình vuông.

Theo cách của Alice, đó là một quả đồi, và số $\pi$ xuất hiện ở đây. Hãy lấy một phần tư vành của một cái đĩa tròn bán kính $1$ đốt. Nó dài $\tfrac{\pi}2$ đốt. Cắt nó thành thật nhiều cây kim tí hon dài bằng nhau. Chúng chỉ đủ mọi hướng, từ *dọc* đến *ngang*, hướng nào cũng nhiều như hướng nào. Xếp các bề ngang chiếm của chúng nối nhau thì được đúng bán kính, tức là $1$ đốt. Vậy $\tfrac{\pi}2$ đốt kim chiếm $1$ đốt, và tính trung bình thì một đốt kim chiếm $\tfrac2\pi$ đốt. Quả đồi chỉ cao bằng một nửa bề ngang chiếm, nên độ cao trung bình của nó là $\tfrac1\pi$, và đó là phần nó chiếm trong hình chữ nhật.

![Hình 5. Đường vẽ ở mức một nửa bề ngang chiếm. Điểm nằm dưới đường thì kim cắt khe. Quả đồi của Alice chiếm 1/π hình chữ nhật, tam giác của Oliver chiếm 1/4 hình vuông. Bên phải là một phần tư vành đĩa cắt làm chín khúc: các bề ngang chiếm nối nhau thành bán kính.](figs/05-vi.svg)

Không ai tính sai cả. Hai bạn chỉ khác nhau ở điều đã giả sử. **Ai nói *ngẫu nhiên* thì phải nói rõ cái gì như nhau**, tức là những kết quả nào đồng khả năng. Toán học không cho biết mô hình nào hợp với một cây kim thật. Cây kim không ai ngắm mà rơi thì chẳng có cớ gì để ý ván lát theo hướng nào, và điều này ủng hộ cách tính theo góc. Ai không tin thì phải thả kim thật và ngồi đếm.

## Con đường đã đi

![Hình 6. Từ dải ruy băng đến một chữ cần được giải thích.](figs/06-vi.svg)

Ấm reo lúc mọi người còn đang lúi húi nhặt kim. Khi ấy là $8$ giờ $41$ phút hơn một chút, và trong lọ có một tấm thẻ ghi *8 giờ 41*. Ông Bodmur đọc, buồn bã lắc đầu rồi lên lầu thay ga trải giường.

Đường lên lầu đi ngang hành lang tròn. Người ta coi hành lang này dài $1$, và vì nó chạy vòng tròn nên không ai biết nó bắt đầu từ đâu. Trên tường, điểm nào cũng có một cái đinh. Ngày xưa có vị khách hỏi ông về một tập hợp đinh, và ô ghi xác suất của tập hợp ấy trên tờ khai đến giờ vẫn bỏ trống. Ghi một độ dài thì không khớp, mà ghi $0$ cũng không xong. Tập hợp kiểu gì mà lạ vậy?

## Bí mật toán học

> **Phân phối đều** trên đoạn $[0,1]$ cho mỗi đoạn con xác suất bằng độ dài của nó:
>
> $$\mathbb P\big([c,d]\big)=d-c\qquad(0\le c\le d\le1).$$
>
> Hợp của hữu hạn khoảng rời nhau, hoặc của một danh sách khoảng rời nhau, có xác suất bằng tổng các độ dài.
>
> **Một điểm không nặng gì.** Với mỗi $x$ ta có $\mathbb P(\{x\})=0$. Vì vậy kể hay không kể hai đầu mút đều như nhau.
>
> **Một danh sách không nặng gì.** Nếu $x_1,x_2,x_3,\dots$ là một danh sách các điểm thì
>
> $$\mathbb P(\{x_1,x_2,x_3,\dots\})=0+0+0+\cdots=0 .$$
>
> Tất cả các phân số từ $0$ đến $1$ xếp được thành một danh sách như thế. Cả đoạn $[0,1]$ có xác suất $1$ nên không xếp được.
>
> Trên đoạn $[a,b]$ thì xác suất của $[c,d]$ là $\dfrac{d-c}{b-a}$.
>
> **Điều ta tạm tin.** Biến cố ở đây là mọi tập hợp làm được từ các khoảng bằng phép *không* và phép *hoặc* dọc theo một danh sách, làm đi làm lại bao nhiêu lần cũng được. Có đúng một xác suất trên tất cả các tập hợp ấy cho mỗi khoảng độ dài của nó: đó là một định lý của lý thuyết độ đo, và ở đây ta chưa chứng minh.
>
> **Cây kim.** Nếu kim dài $\ell$, ván rộng $w\ge\ell$, vị trí và góc đều có phân phối đều, thì xác suất để kim cắt khe là
>
> $$\frac{2\ell}{\pi w}.$$

Cách đọc các ký hiệu: $[c,d]$ là quãng từ $c$ đến $d$, kể cả hai đầu, sách gọi là **đoạn**. Bỏ hai đầu đi thì gọi là **khoảng**. $\{x\}$ là tập hợp chỉ có một điểm $x$. *Phân phối đều* nghĩa là độ dài bằng nhau thì xác suất bằng nhau, và lúc nào cũng phải nói thêm: độ dài của cái gì. Đường viền quả đồi của Alice là một khúc của *đường sin*.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Độ dài là xác suất | Một giờ trên dải ruy băng | Đọc ngay xác suất của thời điểm và vị trí |
| Một khoảnh khắc nặng 0 | Tấm thẻ *8 giờ 23*, hiểu ngày càng nghiêm | Hỏi về từng quãng, đừng hỏi về từng điểm |
| Một danh sách nặng 0 | Mọi phân số của một giờ | Biết rằng đông chưa chắc đã dài |
| Các khoảnh khắc không xếp được thành danh sách | Rốt cuộc ấm vẫn reo | Thấy chỗ điều luật thứ ba không nói gì |
| Ngẫu nhiên | Hai đáp số cho một cây kim | Hỏi trước xem cái gì như nhau |

## Thử nghĩ xem

1. Cứ hai mươi phút có một chuyến tàu, rất đúng giờ. Bạn ra ga mà không xem bảng giờ tàu, và mọi thời điểm đến trong hai mươi phút ấy như nhau. Xác suất để bạn chờ không quá năm phút là bao nhiêu? Xác suất để bạn chờ *đúng* năm phút là bao nhiêu?
2. Viết khoảnh khắc ấm reo thành số thập phân của một giờ, $0{,}x_1x_2x_3\ldots$ Xác suất để ba chữ số đầu không có số $7$ nào là bao nhiêu? Còn xác suất để không bao giờ có số $7$?
3. Theo cách của Oliver, kim nằm *gần dọc theo ván* nhiều hơn so với cách của Alice. Kim của cậu làm với khe một góc dưới $30$ độ với xác suất bao nhiêu, còn kim của Alice thì sao? (Ở góc $30$ độ, kim chiếm bề ngang bằng nửa chiều dài của mình.)

::: {.answers}
**Lời giải.** 1. $\tfrac5{20}=\tfrac14$, và $0$. 2. Với chữ số đầu, $\tfrac1{10}$ dải ruy băng bị loại. Mỗi quãng trong chín quãng còn lại lại mất một phần mười nữa, và cứ thế. Vậy với ba chữ số, xác suất là $\left(\tfrac9{10}\right)^3=0{,}729$. Với $n$ chữ số là $\left(\tfrac9{10}\right)^n$, và số này chạy tới $0$. Hầu chắc chắn sẽ có số $7$ ở đâu đó, dù vẫn có vô số khoảnh khắc không có số $7$ nào. 3. Góc dưới $30$ độ nghĩa là bề ngang dưới nửa đốt. Với Oliver, xác suất ấy là $\tfrac12$. Với Alice là $\tfrac{30}{90}=\tfrac13$.
:::

## Ghi chú lịch sử

**Cây kim giỏi quá mức.** Nhà tự nhiên học Buffon trình bày bài toán cây kim năm 1777. Vì đáp số có chứa $\pi$ nên người ta có thể ước lượng $\pi$ bằng cách thả kim. Năm 1901, Mario Lazzarini báo cáo $3408$ lần thả với cây kim dài $2{,}5$ cm và các đường kẻ cách nhau $3$ cm, trong đó có $1808$ lần cắt. Kết quả là $\tfrac{355}{113}$, đúng đến sáu chữ số thập phân. Chỉ cần thêm hay bớt một lần cắt là được chừng $3{,}140$ hoặc $3{,}143$. Lee Badger xem lại các con số ấy năm 1994, và nhà toán học Antonio Durán viết rằng Lazzarini hoặc rất may mắn, hoặc đã gian lận, mà khả năng sau lớn hơn. Công thức thì không cần ông giúp: chỉ cần vị trí và góc đều có phân phối đều.

*Nguồn: J J O'Connor và E F Robertson, "Georges Louis Leclerc Comte de Buffon", MacTutor History of Mathematics Archive, Đại học St Andrews. Antonio J. Durán, "Lazzarini and Buffon's needle", blog của Instituto de Matemáticas, Universidad de Sevilla, 2019.*

**Tích phân, độ dài, diện tích.** Đó là nhan đề luận án mà Henri Lebesgue bảo vệ ở Paris năm 1902, hồi ông còn dạy ở một trường trung học tại Nancy. Luận án dài 130 trang. Lý thuyết độ đo trong đó cho độ dài cả những tập hợp không phải là khoảng, và ngày nay phân phối đều trên $[0,1]$ được xây trên lý thuyết ấy. Ở đó, một điểm cũng có độ dài $0$.

*Nguồn: J J O'Connor và E F Robertson, "Henri Léon Lebesgue", MacTutor History of Mathematics Archive, Đại học St Andrews.*
