---
title: Nội quy của con đò
form: 2
quote: "Tôi lấy tiền quãng đường. Còn hối hận thì miễn phí."
by: "Bà Fenoth, người lái đò ở bến thứ nhất"
---

Tờ hóa đơn còn dài hơn cả chuyến đò. Sáng ra đã thấy nó nằm trên bàn ăn của nhà đò, giữa lọ mứt và con mèo. Trong đó ghi rằng hôm thứ Hai Oliver đi đò hết mười sáu xu, giá mỗi mười mét là một xu. "Đi tới, từ vạch $0$ đến vạch $3/2$: mười lăm xu. Đi lui, từ $3/2$ về $7/5$: một xu. Hai lần kéo cuối chưa đầy hai mét: miễn phí, vì trông cậu tội quá."

Oliver đọc đi đọc lại hai lần. Kéo tới kéo lui ngần ấy, cuối cùng đò chỉ dừng cách chỗ xuất phát chừng mười bốn xu, mà có cập được bến đâu. Theo ý cậu, đoạn đi lui phải trừ ra chứ không được cộng vào. Cậu tính luôn trên khăn trải bàn: mười lăm trừ một còn mười bốn.

Bà Fenoth vừa lái đò vừa viết hóa đơn. Bà bảo tiếc cho cái khăn. "Cháu mà tìm được một chỗ dừng làm cho đường ngắn đi," bà nói, "thì bà ăn luôn tờ hóa đơn này."

Bà nói thản nhiên đến nỗi Alice đâm tò mò. Vạch trên dây nhiều không ai thử hết. Vậy làm sao bà Fenoth dám chắc rằng trong ngần ấy vạch, không vạch nào làm cho đường ngắn đi được?

## Mười một tấm bảng trên mười hai chiếc đinh

Câu trả lời treo trên tường. Trong nhà đò có mười hai chiếc đinh, và mười một chiếc treo mỗi chiếc một tấm bảng nhỏ ghi một quy tắc. Những tấm bảng ấy có trước cả con đò. Chúng cho biết ta được phép làm gì với các số trên dây. Giáo sư Abel bảo rằng về phép cộng, cả đời ông chưa cần ai dặn thêm câu nào.

| Nhóm | Các quy tắc nói gì | Trên sợi dây |
|---|---|---|
| Cộng, bảng 1 đến 3 | Cộng theo thứ tự nào cũng được. Cộng $0$ thì không đổi. Mỗi số có một số đối kéo nó về $0$. | $1{,}5$ cộng $-1{,}5$ bằng $0$ |
| Nhân, bảng 4 đến 6 | Nhân theo thứ tự nào cũng được. Nhân với $1$ thì không đổi. Mỗi số khác $0$ có một số nghịch đảo đưa nó về $1$. | $4$ nhân $1/4$ bằng $1$ |
| Cả hai, bảng 7 | Được phép nhân phá ngoặc. | $2(1{,}5+0{,}1)=3+0{,}2$ |
| Trước và sau, bảng 8 đến 11 | Trong hai số, hoặc có một số bé hơn, hoặc hai số bằng nhau. Nếu $x<y$ và $y<z$ thì $x<z$. Được cộng cùng một số vào hai vế. Được nhân hai vế với cùng một số lớn hơn $0$. | $2<3$ nên $2+1<3+1$ |

Tập hợp số nào theo đúng bảy bảng đầu thì gọi là một **trường**. Theo đúng cả mười một bảng thì gọi là một **trường sắp thứ tự**. Chiếc đinh thứ mười hai không treo bảng nào. Trên đó chỉ có mũ của Oliver: hôm thứ Hai cậu đem mũ ra đánh cuộc rồi thua, nhưng chẳng ai đến nhận.

![Hình 1. Mười hai chiếc đinh và mười một tấm bảng.](figs/01-vi.svg)

Oliver hơi thất vọng. Mấy điều này cậu biết từ năm bảy tuổi. Nhưng quy tắc cũng như mấy phiến đá của cây cầu: ít ai đứng ngắm đá, người ta nhờ đá mà sang được bên kia.

## Dấu trừ làm gì

Không tấm bảng nào nói điều gì sẽ xảy ra khi nhân với một số bé hơn $0$. Ta phải tự tìm ra, và cách tìm là thế này. Lấy $2<3$ rồi cộng $-5$ vào hai vế, việc này bảng 10 cho phép. Ta được $-3<-2$. Hai số vừa mang thêm dấu trừ, vừa đổi chỗ cho nhau. Với $x<y$ bất kỳ, ta cộng $-x-y$ vào hai vế. Bên trái $x+(-x-y)$ là $-y$, bên phải $y+(-x-y)$ là $-x$, vậy $-y<-x$.

![Hình 2. Các vạch ở phía sau chỗ xuất phát mang dấu trừ. Xoay nửa vòng quanh 0 thì 2 sang -2 và 3 sang -3: vạch nào trước kia ở bên phải hơn thì nay ở bên trái hơn.](figs/02-vi.svg)

Phía sau chỗ xuất phát, dây còn chạy xuyên qua tường nhà đò đến cái trục quay, và các vạch ở đoạn ấy mang dấu trừ. Dấu trừ xoay sợi dây nửa vòng quanh điểm $0$, nên vạch đang ở trước thì thành ở sau. Nhân với $-4$ nghĩa là kéo giãn gấp $4$ rồi xoay. Vì vậy, nhân với một số bé hơn $0$ thì thứ tự **đổi chiều**: từ $2<3$ ta được $-4\cdot2>-4\cdot3$. Từ ngày có nghề tính toán, đã có người quên điều này.

Từ đó suy ra thêm nhiều điều. Số lớn hơn $0$ nhân với chính nó thì lớn hơn $0$, theo bảng 11. Số bé hơn $0$ nhân với chính nó thì bị xoay hai lần, nên cũng lớn hơn $0$. Vậy **bình phương không bao giờ bé hơn $0$**. Mà $1=1\cdot1$ và $1$ khác $0$, nên $1$ lớn hơn $0$. Có thể bạn nghĩ điều này ai chẳng biết. Nhưng có phải cứ ở đâu có cộng, có nhân thì đều như thế không?

Hãy nghĩ đến ngọn đèn cầu thang trong nhà đò. Nó có một nút bấm ở trên và một nút bấm ở dưới. Bấm một lần, đèn đổi. Bấm hai lần, đèn lại như cũ. Ta viết $0$ cho "để yên" và $1$ cho "bấm", khi ấy $1+1=0$. Phép nhân thì vẫn như thường: $1\cdot1=1$, còn nhân với $0$ thì được $0$. Bây giờ thử bảy bảng đầu xem. Thử nhanh thôi, vì chỉ có hai số. Số đối của $1$ là chính $1$, vì $1+1=0$, và số nghịch đảo của $1$ cũng là $1$. Cả bảy bảng đều đúng. Có điều ở đây không thể có thứ tự. Số $1$ vẫn là bình phương của chính nó và khác $0$, nên nó phải lớn hơn $0$. Cộng $1$ vào hai vế của $0<1$, ta được $1<0$. Hai điều ấy không thể cùng đúng.

![Hình 3. Ngọn đèn cầu thang. Số 1 là một lần bấm. Bấm một lần rồi bấm thêm lần nữa thì cũng như không bấm, nên không thể nói số nào đứng trước số nào.](figs/03-vi.svg)

Thế mới biết bốn tấm bảng cuối không phải treo cho đẹp. Sợi dây có trước có sau, còn cái nút đèn thì không.

## Hai mươi mét phía sau chỗ xuất phát

Muốn soát hóa đơn, ta cần một con số chỉ cho biết đi bao xa, không cần biết đi về phía nào. **Giá trị tuyệt đối** $|x|$ là độ lớn của $x$ khi bỏ dấu: $|1{,}5|=1{,}5$ và $|-0{,}1|=0{,}1$. Nói chung, $|x|=x$ nếu $x$ không bé hơn $0$, và $|x|=-x$ nếu $x$ bé hơn $0$. Nhờ nó ta có **khoảng cách** giữa hai vạch: lấy số này trừ số kia, trừ theo chiều nào cũng được, rồi lấy độ lớn của kết quả.

![Hình 4. Khoảng cách là độ lớn của hiệu. Từ -2 đến 3 là 5, vì hai độ lớn 2 và 3 nằm ở hai phía của số 0.](figs/04-vi.svg)

$$|x-y|=|y-x|$$

Giờ thì có thể nói lại ý của Oliver mà không cần khăn trải bàn. Cậu muốn cộng các lần di chuyển kèm theo dấu, $1{,}5$ với $-0{,}1$, thành $1{,}4$. Con số này cũng có ích: nó cho biết cuối cùng đò ở đâu. Nhưng bà Fenoth lấy tiền theo quãng đường, chứ không theo chỗ đò dừng. Nếu tính như Oliver thì qua sông rồi quay về chẳng mất đồng nào. Oliver hỏi liệu có thu xếp được như vậy không.

Không được. Thế là cậu ra sông tìm chỗ dừng làm cho đường ngắn đi. Chuyến nào cũng đi từ $0$ đến $1{,}4$, còn ở giữa thì cậu muốn dừng đâu, bà Fenoth kéo cần ở đó.

| Dừng ở | Đi tới chỗ dừng | Từ đó đến 1,4 | Cả thảy |
|---|---:|---:|---:|
| 0,7 | 0,7 | 0,7 | 1,4 |
| 1 | 1 | 0,4 | 1,4 |
| 1,5 | 1,5 | 0,1 | 1,6 |
| −0,2 | 0,2 | 1,6 | 1,8 |

Ở lần dừng cuối, cậu cho đò lùi về tận trục quay, hai mươi mét phía sau chỗ xuất phát, vì chắc không ai ngờ tới. Sợi dây chẳng tỏ vẻ ngạc nhiên. Chuyến nào cũng ghi vào hóa đơn, và đến giờ uống trà thì mười sáu xu đã thành bảy mươi tám, chưa kể những lượt quay về. Alice viết xuống dưới cùng:

::: {.verse}
**Đi vòng**

| Thử dừng ngay giữa lối,
| Thử dừng quá ra xa,
| Thử lùi rồi mới tiến,
| Có rẻ đi đâu mà!
|
| "Vòng qua đây, sang đó,
| Thế nào chẳng ngắn hơn!"
| Kéo xong ngồi tính lại,
| Hóa đơn vẫn hóa đơn.
|
| Dừng ngay trên lối đi
| Thì không thêm đồng nào.
| Dừng ở ngoài lối ấy,
| Trả cả ra lẫn vào.
:::

![Hình 5. Ba chỗ dừng. Dừng ngay trên lối đi thì không đổi gì, dừng ở ngoài thì phần đi lạc phải trả hai lần.](figs/05-vi.svg)

## Vì sao không chỗ dừng nào ngắn hơn

Bốn chuyến đò không nói được gì về chuyến thứ năm. Nhưng bây giờ các tấm bảng có thể làm việc ấy. Gọi lần di chuyển thứ nhất là $x$, lần thứ hai là $y$, kèm theo dấu. Với hai đoạn trên hóa đơn, đó là $1{,}5$ và $-0{,}1$. Cuối cùng đò ở vạch $x+y$, còn bà Fenoth tính tiền theo $|x|+|y|$.

Số $x$ nào cũng bị kẹp giữa $-|x|$ và $|x|$. Chỉ cần biết bấy nhiêu là đủ:

$$\begin{gathered}-1{,}5\le 1{,}5\le 1{,}5\\ -0{,}1\le -0{,}1\le 0{,}1\end{gathered}$$

Bây giờ cộng hai dòng lại. Các tấm bảng cho phép, vì cộng cùng một số vào hai vế thì thứ tự không đổi, và hai bước như thế nối được với nhau. Ta có $-1{,}6\le1{,}4\le1{,}6$. Tổng bị kẹp giữa $-1{,}6$ và $1{,}6$, mà số nào bị kẹp ở đó thì độ lớn không quá $1{,}6$.

![Hình 6. Lần đầu bị kẹp giữa -1,5 và 1,5, lần sau giữa -0,1 và 0,1. Cộng lại thì bị kẹp giữa -1,6 và 1,6.](figs/06-vi.svg)

Trong mấy dòng trên, không chỗ nào cần đến đúng số $1{,}5$ hay đúng số $0{,}1$. Với mọi $x$ và $y$, phép cộng ấy cho

$$-(|x|+|y|)\ \le\ x+y\ \le\ |x|+|y|,$$

và do đó

$$|x+y|\le|x|+|y|.$$

Đây là **bất đẳng thức tam giác**. Trên một bãi cỏ, nó nói rằng một cạnh của tam giác không bao giờ dài hơn tổng hai cạnh kia, cái tên cũng từ đó mà ra. Trên sợi dây, tam giác ấy đã bị gập bẹp lại. Khi nào hai vế bằng nhau? Nếu hai lần di chuyển cùng chiều, hoặc có một lần bằng $0$, thì không mất gì: $|3+2|=5$ và $3+2=5$. Nếu chúng ngược chiều thì có phần hao: $|5-2|=3$, còn $5+2=7$. Ai đổi ý giữa đường thì phải trả hai lần, một lần đi, một lần về.

Người không đi đò cũng cần đến quy tắc này. Một bác thợ mộc ghép hai tấm ván nối đầu nhau, mỗi tấm có thể sai một milimét. Tấm hơi dài, tấm hơi ngắn, vậy mặt bàn sai bao nhiêu? Nhiều nhất là hai milimét, dấu ra sao cũng mặc. Ai phải cộng những con số chỉ gần đúng thì đều dựa vào bất đẳng thức ấy.

Nó còn cho ta một cách nói gọn chữ "gần". Câu $|x-c|<r$ nghĩa là $x$ cách $c$ chưa tới $r$, bất kể ở phía nào, tức là $c-r<x<c+r$. Nếu đò phải cách vạch ở mét thứ $100$ chưa tới $3$ mét thì đò phải nằm giữa mét thứ $97$ và mét thứ $103$.

![Hình 7. Một ô cửa quanh c. Hai câu |x - c| < r và c - r < x < c + r nói cùng một điều.](figs/07-vi.svg)

Khi $x$ nằm lẫn trong một biểu thức, cách này vẫn dùng được. Câu $|2x-5|<3$ nói rằng $-3<2x-5<3$. Cộng $5$ vào khắp nơi, ta được $2<2x<8$. Chia đôi, ta được $1<x<4$.

## Con đường đã đi

![Hình 8. Từ một tờ hóa đơn đến một quy tắc cho mọi đường vòng.](figs/08-vi.svg)

Oliver trả tiền. Cậu xin giữ tờ hóa đơn làm kỷ niệm, vì từ trước tới nay cậu chưa làm việc gì kỹ càng đến thế. Bà Fenoth lấy tay áo lau các tấm bảng, như tối nào bà cũng lau, và ngân nga:

::: {.verse}
**Mười một tấm bảng**

| Cộng sau, cộng trước tùy người,
| Tổng không hề đổi, mười mươi vẫn nguyên.
| Số không cộng đến ngồi yên,
| Nhân cùng số một chẳng phiền đến ai.
| Dấu trừ lật ngược dây dài,
| Trừ thêm cái nữa, lần hai lại về.
| Bảng treo mười một, sạch ghê,
| Đinh thừa một chiếc, chẳng hề ai hay.
:::

Alice nhìn chiếc đinh thứ mười hai. Cộng hay nhân các phân số thì lại được phân số, cô nghĩ, và các phân số cũng có trước có sau đàng hoàng. Vậy chỉ riêng các phân số đã theo đúng cả mười một tấm bảng. Thế nhưng không phân số nào có bình phương bằng $2$, nên trên sợi dây toàn phân số, cánh cổng ở bến không có vạch. Do đó, điều gì suy ra được từ mười một tấm bảng thì cũng không bao giờ hứa được một vạch ở đó, vì với sợi dây có lỗ, các tấm bảng vẫn bằng lòng như thường. Phải viết gì lên tấm bảng thứ mười hai để không còn cái lỗ nào như thế nữa?

## Bí mật toán học

> **Trường sắp thứ tự** là một tập hợp có hai phép toán $+$ và $\cdot$, hai phần tử khác nhau $0$ và $1$, và một thứ tự $<$, sao cho với mọi $x,y,z$:
>
> **Phép cộng.** $x+y=y+x$ và $(x+y)+z=x+(y+z)$; $x+0=x$; mỗi $x$ có số đối $-x$ với $x+(-x)=0$.
>
> **Phép nhân.** $xy=yx$ và $(xy)z=x(yz)$; $x\cdot1=x$; mỗi $x\ne0$ có số nghịch đảo $x^{-1}$ với $x\,x^{-1}=1$.
>
> **Cả hai (tính phân phối).** $x(y+z)=xy+xz$.
>
> **Thứ tự.** Trong $x<y$, $x=y$, $y<x$ có đúng một điều xảy ra; nếu $x<y$ và $y<z$ thì $x<z$; nếu $x<y$ thì $x+z<y+z$; nếu $x<y$ và $0<z$ thì $xz<yz$.
>
> **Hệ quả.** $0\cdot x=0$. Nếu $x<y$ và $z<0$ thì $xz>yz$. Luôn có $x^2\ge0$, và $1>0$. Nếu $0<x<y$ thì $0<\frac1y<\frac1x$.
>
> **Giá trị tuyệt đối.** $|x|=x$ nếu $x\ge0$ và $|x|=-x$ nếu $x<0$. **Bất đẳng thức tam giác:** $|x+y|\le|x|+|y|$, và với chỗ dừng $z$: $|x-y|\le|x-z|+|z-y|$.

Cách đọc các ký hiệu: $x^{-1}$ là số nghịch đảo của $x$, cũng viết là $\frac1x$. Dấu $\le$ nghĩa là "bé hơn hoặc bằng". Hệ quả cuối về $\frac1x$ là quy tắc chia bánh: thêm khách thì miếng nhỏ đi. Dạng có chỗ dừng cũng là quy tắc cũ, với hai lần di chuyển $x-z$ và $z-y$, cộng lại bằng $x-y$.

Tập hợp $\mathbb Q$ các phân số và tập hợp các số thực đều là trường sắp thứ tự. Nút đèn với $1+1=0$ là một trường không thể có thứ tự. Vì sao $0\cdot x=0$? Vì $0\cdot x=(0+0)\cdot x=0\cdot x+0\cdot x$, bớt ở mỗi vế một $0\cdot x$ thì xong.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Trường sắp thứ tự | Mười một tấm bảng | Biết mình được phép làm gì |
| Nhân với số bé hơn $0$ | Xoay nửa vòng quanh $0$ | Nhớ đổi chiều dấu $<$ cho kịp |
| $1+1=0$ | Ngọn đèn cầu thang | Thấy rằng không phải ở đâu cũng có thứ tự |
| $\lvert x-y\rvert$ | Quãng đường giữa hai vạch | Đo mà không cần biết chiều |
| Bất đẳng thức tam giác | Dừng ở ngoài thì trả gấp đôi | Cộng các sai số cho yên tâm |
| $\lvert x-c\rvert<r$ | Ô cửa quanh $c$ | Nói chữ "gần" bằng số |

## Thử nghĩ xem

1. Một con đò đi từ $-3$, ghé $6$, rồi tới $4$. Quãng đường dài bao nhiêu, đi thẳng thì dài bao nhiêu, và đoạn nào phải trả hai lần?
2. Oliver giải $-4x<12$ và được $x<-3$. Hãy thử đáp số ấy với $x=0$ rồi sửa lại.
3. Với những số $x$, $y$ nào thì $|x+y|$ bằng đúng $|x|+|y|$?

::: {.answers}
**Lời giải.** 1. Quãng đường là $9+2=11$, đi thẳng là $7$. Đoạn từ $4$ đến $6$ phải trả hai lần, và $11-7=2\cdot2$. 2. Với $x=0$ ta có $0<12$ là đúng, nhưng $0<-3$ là sai. Cậu nhân với $-\frac14$ mà quên đổi chiều. Đáp số đúng là $x>-3$. 3. Khi $x$ và $y$ cùng dấu, hoặc khi ít nhất một số bằng $0$.
:::

## Ghi chú lịch sử

**Quy tắc trong cuốn sách giáo khoa lâu đời.** Trong quyển I của bộ Cơ sở, Euclid chứng minh Mệnh đề 20: trong mọi tam giác, tổng hai cạnh bất kỳ lớn hơn cạnh còn lại. Ông không bảo rằng điều ấy ai chẳng thấy. Ông đặt cạnh thứ hai nối thẳng hàng với cạnh thứ nhất, rồi chỉ ra rằng góc đối diện với đoạn nối dài ấy lớn hơn góc kia. Heron ở Alexandria, sống vào thế kỷ thứ nhất, dùng chính mệnh đề này để tìm đường ngắn nhất từ một điểm đến một điểm khác mà phải chạm vào một đường thẳng cho trước. Đường tốt nhất chạm vào rồi rời đi theo hai góc bằng nhau. Trong mọi lối đi có ghé lại, đó là lối ít phí nhất.

*Nguồn: D. E. Joyce, Euclid's Elements, quyển I, mệnh đề 20, kèm phần chú giải, Đại học Clark.*

**Bảng nội quy cho mọi con số.** Năm 1900, David Hilbert không dựng số thực từ phân số như những người trước ông. Ông viết ra những điều mà số thực phải tuân theo, thành mười tám tiên đề. Tiên đề là quy tắc ta đặt ra chứ không chứng minh. Mười sáu tiên đề trong đó tả đúng cái mà ngày nay ta gọi là trường có thứ tự. Ông đếm theo cách của mình, nên mười sáu tiên đề ấy không nói gì nhiều hơn mười một tấm bảng của nhà đò. Còn lại hai tiên đề, trong đó tiên đề về tính đầy đủ đòi hỏi đúng thứ mà các phân số không có. Chiếc đinh trống trong nhà đò đang đợi một điều như thế.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The real numbers: Stevin to Hilbert", MacTutor History of Mathematics Archive.*
