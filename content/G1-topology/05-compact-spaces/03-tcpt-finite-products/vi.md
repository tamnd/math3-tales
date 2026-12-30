---
title: Chỗ hẹp nhất trong lối đi
form: 2
quote: "Thang này to quá, xin đổi thang mảnh hơn. Không, mảnh hơn nữa cơ."
by: "Bảng treo ở lối đi không có trần"
---

Một bức tường rộng bằng một sợi dây và cao bằng một sợi dây. Đấy không phải câu đố, mà là cách ông Bernard ghi vào phiếu: $[0,1]\times[0,1]$. Mỗi điểm của bức tường có hai con số, số thứ nhất nói điểm ấy ở cách bao xa dọc theo sàn, số thứ hai nói điểm ấy ở cao bao nhiêu. Một thế giới ghép từ hai thế giới khác theo cách này gọi là **tích** của chúng, còn hai thế giới kia là hai **thừa số**.

Thảm của bức tường là những tập mở của mặt phẳng, phần nằm trên tường. Thảm có thể mang hình gì cũng được, thủng lỗ hay có tua cũng được, miễn là quanh mỗi điểm của tấm thảm có một hình chữ nhật nhỏ nằm trong chính tấm ấy. Việc của ông Bernard là xem có phải khách mang thảm gì đến thì vài tấm cũng đủ hay không.

Khởi đầu khá suôn sẻ. Trên mỗi điểm của sàn có một **cột** của bức tường, mảnh như sợi tóc và cao bằng một sợi dây. Cột chẳng qua là sợi dây dựng đứng, nên compact: vài tấm thảm là phủ kín. Ông làm sang cột bên cạnh, rồi cột kế tiếp. Đến giờ cơm trưa thì ông hiểu là mình gay rồi. Mỗi cột vài tấm thì rất tốt, nhưng có tới vô số cột.

![Hình 1. Bức tường với một cột. Ba tấm thảm phủ kín cột này. Cột bên cạnh có thể cần những tấm khác.](figs/01-vi.svg)

Giá như những tấm phủ kín một cột cũng phủ luôn một chút bên trái và một chút bên phải thì có thể làm theo từng dải, mỗi dải lo xong vô số cột một lượt. Vậy câu hỏi là: **bên cạnh một cột có khoảng trống nào dùng chung được cho mọi độ cao không?** Người tìm ra chỗ hiểm của câu hỏi này là Oliver, và cậu tìm ra bằng cách mắc kẹt.

## Lối đi không có trần

Thư viện có một lối đi giữa hai kệ bách khoa toàn thư. Một vạch trắng chạy thẳng lên ở chính giữa. Lối đi không có trần, để lúc nào cũng còn chỗ cho một tập nữa. Càng lên cao, hai kệ càng sát vào nhau. Ở độ cao $y$ mét, mỗi bên vạch trắng còn trống $\frac1y$ mét.

Oliver leo lên một cái thang rộng 10 cm. Thang đứng đúng giữa vạch, nên mỗi bên cần 5 cm.

| Độ cao | Khoảng trống mỗi bên | Đủ chỗ cho thang không? |
|---:|---:|---|
| 1 m | 100 cm | đủ |
| 2 m | 50 cm | đủ |
| 10 m | 10 cm | đủ |
| 20 m | 5 cm | thang chạm cả hai bên |
| 100 m | 1 cm | không |

Tới 20 mét thì cậu dừng, vì hết đường lên. Cậu ở giữa tập HÀ MÃ và tập HẢI CẨU, mỗi khuỷu tay gác lên một con. Giáo sư Abel xách đèn lồng tới, hỏi vọng lên xem trên ấy còn chỗ không. "Chỗ nào cũng còn!" Oliver đáp xuống. "Cao mấy cũng còn! Có mỗi cái thang của cháu là không biết thôi."

![Hình 2. Lối đi hẹp dần và không có trần. Cái thang rộng 10 cm dừng ở độ cao 20 m.](figs/02-vi.svg)

Cậu nói đúng hoàn toàn. Ở độ cao nào cũng còn một chút chỗ trống bên vạch trắng. Thang rộng 1 cm thì lên được tới 200 mét, thang rộng 1 mm lên được tới 2000 mét, rồi cũng kẹt. Không cái thang nào đi được suốt cả lối, vì lối đi này không có chỗ hẹp nhất.

Người ta phải dùng dây thừng đưa cậu xuống. Ở phòng bên có một lối đi xây theo đúng bản vẽ ấy, nhưng có trần ở độ cao 8 mét. Chỗ hẹp nhất nằm ở trên cùng, mỗi bên còn 12,5 cm. Vẫn cái thang ấy đứng thẳng được từ sàn tới trần, và Oliver leo hết thang, một tay còn đút túi quần.

::: {.verse}
**Giữa hà mã và hải cẩu**

| Dưới chân thì rộng mênh mang,
| Lên cao chỉ đủ một hàng kiến qua.
| Chỗ nào cũng trống đấy mà,
| Chỉ không đủ chỗ cho ta với thang.
| Ai ơi đóng hộ trần ngang,
| Cao mười hay chín mươi gang cũng đành.
| Có trần, thang cứ vót thanh,
| Vót thêm chút nữa là thành: tới nơi.
:::

## Ô cửa hẹp nhất trong vài ô cửa

Không có trần thì đã có cột compact làm thay. Lấy vài tấm thảm phủ kín cột đứng trên điểm $x$ của sàn rồi khâu liền lại. Ta được một tập mở $W$ của bức tường, và cả cột nằm gọn trong đó. Khi đó quanh mỗi điểm của cột có một hình chữ nhật nhỏ nằm trong $W$, giống như một ô cửa có chiều cao và bề rộng nhất định. Có vô số ô cửa, và có khi chẳng ô nào hẹp nhất. Nhưng chiều cao của các ô cửa hợp lại phủ kín cột, mà cột thì compact. Vậy chỉ cần vài ô là đủ đi từ sàn lên tới đỉnh, và **trong vài ô cửa thì phải có một ô hẹp nhất.**

Chẳng hạn cột đứng ở $x=0{,}5$ và ba ô cửa là đủ.

| Ô cửa phủ các độ cao | Khoảng trống mỗi bên cột |
|---|---:|
| từ sàn đến $0{,}4$ | $0{,}2$ |
| từ $0{,}3$ đến $0{,}75$ | $0{,}08$ |
| từ $0{,}6$ đến đỉnh | $0{,}15$ |

Ô hẹp nhất có $0{,}08$. Vậy cả dải từ $0{,}42$ đến $0{,}58$, suốt từ sàn lên đỉnh, nằm trong $W$. Sách gọi điều này là **bổ đề ống**: tập mở nào chứa trọn một cột compact thì cũng chứa trọn một dải quanh cột ấy.

![Hình 3. Ba ô cửa từ sàn lên đỉnh. Ô hẹp nhất quyết định dải rộng bao nhiêu.](figs/03-vi.svg)

Ta lại gặp ngọn đèn nhỏ nhất trong phòng đọc. Trong vài thứ thì có một thứ nhỏ nhất, và người ta cần đến thế giới compact chính là để chỉ còn vài thứ.

## Mười bốn tấm thảm

Bây giờ ông Bernard làm lại từ đầu. Trên mỗi điểm của sàn có một cột, và vài tấm thảm phủ kín cột. Vài tấm ấy khâu liền lại thì chứa trọn cả một dải quanh cột. Thế là cùng mấy tấm ấy làm xong việc cho cả một dải.

Mỗi dải có một chân nằm trên sàn, và chân ấy là một khoảng mở của sàn. Tất cả các chân hợp lại phủ kín sàn. Mà sàn là sợi dây đủ hai đầu, nên chỉ cần vài chân. Tối hôm ấy, trong sổ của ông Bernard còn lại bốn dải.

| Dải, tính trên sàn | Số thảm phủ kín dải |
|---|---:|
| từ đầu bên trái đến $0{,}3$ | 3 |
| từ $0{,}2$ đến $0{,}55$ | 5 |
| từ $0{,}5$ đến $0{,}8$ | 2 |
| từ $0{,}7$ đến đầu bên phải | 4 |

Bốn dải, mỗi dải nhiều nhất năm tấm. Ông giữ lại $3+5+2+4=14$ tấm, có khi còn ít hơn nếu có tấm bị đếm hai lần, và bức tường vào vali. Lý lẽ này chẳng có gì là riêng của bức tường. **Nếu hai thế giới compact thì tích của chúng compact.** Một căn phòng là bức tường nhân với một sợi dây, nên cũng vào được, và tích của năm hay năm mươi thế giới compact cũng vào được, cứ thêm lần lượt từng thừa số.

![Hình 4. Bốn dải phủ kín bức tường, và mỗi dải chỉ cần vài tấm thảm.](figs/04-vi.svg)

::: {.verse}
**Cách xếp một bức tường**

| Cột đầu mảnh tựa sợi tơ,
| Phủ dăm ba tấm, ai ngờ lan ra.
| Từ sàn lên tới trần nhà
| Kín luôn một dải, khéo là khéo tay.
| Dải này rồi lại dải này,
| Vài chân là kín sàn ngay, khỏi nhiều.
| Tường cao rộng biết bao nhiêu,
| Thế mà ta trải chỉ chiều nay xong.
:::

## Những gì nằm vừa trong một cái hộp

Đã xếp được bức tường thì bao nhiêu thứ khác cũng được theo mà không tốn thêm công. Một phần của mặt phẳng gọi là **bị chặn** nếu nằm trọn trong một hình vuông nào đó, to mấy cũng được. Một hình vuông to có đủ mép là tích của hai sợi dây đủ hai đầu, nên compact. Từ buổi tối trong phòng đọc, ta biết phần đóng của một thế giới compact thì compact. Vậy phần nào của mặt phẳng vừa đóng vừa bị chặn thì compact.

Chiều ngược lại cũng đúng. Một phần compact của mặt phẳng thì đóng, theo lý lẽ về ngọn đèn nhỏ nhất. Phần ấy cũng bị chặn: cứ phủ bằng các hình vuông đủ mọi cỡ quanh điểm giữa, vài hình phải là đủ, và hình to nhất trong số ấy chứa tất cả. Đó là định lý Heine và Borel cho mặt phẳng. Định lý cũng đúng y như vậy cho đường thẳng, cho không gian quanh ta và cho thế giới của $n$ con số, nơi mỗi điểm là một bộ $n$ con số. **Ở đó, compact nghĩa là đóng và bị chặn.**

Bảng dưới đây thử năm phần của mặt phẳng. Đường cong $xy=1$ trong bảng gồm mọi điểm có hai con số nhân với nhau bằng $1$, như $(1;1)$, $(2;\frac12)$ và $(\frac1{10};10)$.

| Phần của mặt phẳng | Đóng? | Bị chặn? | Compact? |
|---|---|---|---|
| Hình tròn có cả viền | có | có | có |
| Hình tròn không có viền | không | có | không |
| Trục ngang | có | không | không |
| Đường cong $xy=1$ | có | không | không |
| Ba kệ rời nhau, mỗi kệ là một sợi dây đủ hai đầu | có | có | có |

![Hình 5. Hình tròn có viền và ba chiếc kệ là compact. Hình tròn không viền và đường cong xy = 1 thì không. Mép kẻ nét đứt không thuộc về tập hợp.](figs/05-vi.svg)

Nhiều người thích phép thử này đến mức tưởng rằng đó là nghĩa của từ compact. Ra khỏi thế giới của $n$ con số thì cách hiểu ấy sai. Hãy nhìn lại sợi dây đã mất hai đầu, nhưng lần này coi sợi dây là cả một thế giới, không còn là một phần của đường thẳng. Đường thẳng thì thấy thiếu hai đầu, còn thế giới này không biết đến đầu nào, và chẳng có gì nằm ngoài nó cả. Vậy xét trong chính nó, toàn bộ sợi dây là tập đóng. Sợi dây cũng không dài quá một mét. Vậy mà vẫn không compact, chuyện này thì Oliver biết rõ hơn ai hết.

## Những cái bóng

Alice treo chiếc đèn lồng thật cao phía trên một khối gỗ hình lập phương để ánh sáng rọi thẳng xuống, và khối gỗ đổ bóng trên sàn. Cái bóng quên độ cao, chỉ giữ lại chỗ trên sàn. Đó là một cỗ máy liên tục. Vậy bóng của một thế giới compact thì compact, và nhờ thế có luôn chiều ngược lại của định lý: **nếu tích của hai thế giới khác rỗng là compact thì mỗi thừa số đều compact**, vì mỗi thừa số là một cái bóng của tích. Dải lụa rộng một mét mà dài vô tận thì đừng hòng vào vali.

Thế bóng của một tập đóng có đóng không? Hãy lấy đường cong $xy=1$, một tập đóng của mặt phẳng. Bóng của đường cong trên trục ngang là cả trục trừ điểm $0$, vì mỗi $x$ khác $0$ có độ cao $\frac1x$. Đây không phải tập đóng. Ở gần $0$, đường cong chạy vút lên cao, và cái bóng để rơi mất một điểm.

Trong lối đi có trần thì không thể xảy ra chuyện đó. Nếu các độ cao hợp thành một thế giới compact thì **bóng của mỗi tập đóng trên sàn là tập đóng.** Lý do chính là bổ đề ống. Lấy một điểm $x$ của sàn nằm ngoài cái bóng. Thế thì cả cột trên $x$ nằm ngoài tập đóng, mà phía ngoài ấy là tập mở. Vậy cả một dải quanh cột nằm ở ngoài, và chân của dải cho $x$ khoảng trống cần có.

![Hình 6. Không có trần, bóng của một đường cong đóng bị thủng một điểm. Có trần, đường cong dừng lại, và bóng là tập đóng. Hình chỉ vẽ nửa bên phải của đường cong.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ sợi tóc đến một dải, từ các dải đến bức tường.](figs/07-vi.svg)

Muốn xếp một tích, ta xếp một cột, tìm ô hẹp nhất trong vài ô cửa rồi được luôn cả một dải. Sau đó vài dải là đủ. Vô số cột đã được phủ kín, mà ông Bernard chỉ phải giữ lại mười bốn tấm thảm.

Nhưng trời đã khuya. Ông Bernard cất tấm thảm cuối cùng lên kệ rồi đấm lưng. Gặp thế giới mới nào ông cũng phải sẵn sàng đón đủ mọi thứ thảm mà khách có thể mang đến, và ông đã làm như vậy suốt bốn mươi năm. Có phép thử nào nhanh hơn thảm không?

## Bí mật toán học

> **Bổ đề ống.** Cho $Y$ compact và cho $W$ là tập mở của $X\times Y$ chứa trọn cột $\{x\}\times Y$. Khi đó có tập mở $U$ của $X$ sao cho $x\in U$ và $U\times Y\subseteq W$.
>
> **Tích hữu hạn.** Tích của hữu hạn không gian compact là compact. Nếu một tích các không gian khác rỗng là compact thì mỗi thừa số đều compact.
>
> **Heine và Borel.** Một tập con của $\mathbb R^n$ là compact khi và chỉ khi tập ấy đóng và bị chặn.
>
> **Bóng.** Nếu $Y$ compact thì phép chiếu $X\times Y\to X$ đưa tập đóng thành tập đóng.

$X\times Y$ là thế giới của mọi cặp $(x;y)$ với $x$ lấy từ $X$ và $y$ lấy từ $Y$. Dấu $\subseteq$ đọc là "nằm trong". $\mathbb R^n$ là thế giới mà mỗi điểm là một bộ $n$ con số, còn phép chiếu là cỗ máy giữ lại $x$ và quên $y$.

## Sổ tay của Alice

| Ý | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích | Mỗi điểm của bức tường có hai con số | Dựng thế giới lớn từ thế giới nhỏ |
| Lối đi không trần | Oliver giữa HÀ MÃ và HẢI CẨU | Thấy rằng chỗ nào cũng trống chưa chắc đã lọt |
| Bổ đề ống | Ô hẹp nhất trong vài ô cửa | Biến một cột thành một dải |
| Tích compact | Bốn dải, mười bốn tấm thảm | Xếp tường, phòng và hộp |
| Đóng và bị chặn | Vật có đủ viền nằm trong hộp | Thử nhanh các phần của mặt phẳng |
| Cái bóng | Đường cong chạy vút lên cao | Biết khi nào bóng còn giữ được mép |

## Thử nghĩ xem

1. Oliver mang một cái thang rộng 4 cm vào lối đi không trần. Tới độ cao nào thì thang chạm vào hai kệ?
2. Lấy bức tường rồi bỏ đi đúng một điểm ở góc. Bóng trên sàn vẫn là sợi dây đủ hai đầu, bóng trên cạnh bên cũng thế. Phần còn lại của bức tường có compact không?
3. Tập các điểm $(x;y)$ của mặt phẳng có $x^2+4y^2\le 4$ có compact không? Còn $x^2-4y^2\le 4$ thì sao? Hãy xem trước những điểm nằm trên hai trục.

::: {.answers}
**Lời giải.** 1. Mỗi bên cần 2 cm, và $\frac1y=0{,}02$ cho $y=50$ mét. 2. Không. Phần còn lại không đóng, vì thiếu điểm ở góc trong khi có những điểm của bức tường gần góc ấy bao nhiêu cũng được. Hai cái bóng compact chưa chứng tỏ được chính vật ấy compact. 3. Tập thứ nhất là một hình bầu dục có đủ viền, đi từ $-2$ đến $2$ trên trục ngang và từ $-1$ đến $1$ trên trục đứng. Tập này đóng và nằm trong hình vuông từ $-2$ đến $2$, nên compact. Tập thứ hai chứa cả trục đứng, vì $-4y^2\le 4$ đúng với mọi $y$, nên không bị chặn và không compact.
:::

## Ghi chú lịch sử

**Bổ đề hầu như không ai để ý.** Năm 1895, Pierre Cousin viết một bài báo dài về hàm nhiều biến. Trong đó có một bổ đề nói về một mảnh của mặt phẳng nằm trong một đường viền kín. Giả sử mỗi điểm của mảnh ấy, kể cả điểm trên viền, là tâm của một đường tròn, nhỏ mấy cũng được. Khi đó có thể chia mảnh ấy thành hữu hạn miền, miền nào cũng nằm trong một đường tròn như thế. Đó chính là bức tường với những tấm thảm, mười một năm trước khi có từ compact. Bổ đề này phần lớn bị bỏ qua. Bổ đề thường được gán cho Lebesgue, người công bố chứng minh của mình năm 1904.

*Nguồn: Manya Raman-Sundström, "A pedagogical history of compactness", arXiv 1006.4131, 2014.*
