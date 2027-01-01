---
title: Cứ xuống một chút
form: 2
quote: "Tôi chưa bao giờ bị lạc. Chỉ có một lần cái nhà của tôi đi đâu mất ba ngày."
by: "Một người đi bộ, kể lại ở Nhà Gỗ Tròn"
---

Bác giữ Nhà Gỗ Tròn chỉ có một quy tắc để đi trong sương mù, ngắn đến nỗi bác khâu được nó vào lớp lót mũ: cứ xuống một chút.

Bác đứng ở cửa mà giảng. Dưới đáy thung lũng dài sau nhà có một cái giếng, và giếng nằm ở chỗ thấp nhất. Không nhìn thấy gì thì lấy gậy dò xem đất thấp dần về phía nào, đi về phía ấy một chút, rồi lại dò. Đời bác chưa từng giải phương trình để đi lấy nước. Bác đưa cho ba người ba cái xô và một cuộn dây. Thế là Alice, Oliver và giáo sư Abel bước ra ngoài, nơi trắng xóa đến mức cái mũi của chính mình cũng chỉ còn là lời đồn.

::: {.verse}
**Quy tắc đi trong sương**

| Sương dày chẳng thấy chân mình,
| Tay cầm cây gậy, lặng thinh mà dò.
| Xuống từng bước nhỏ, đừng lo:
| Bước dài quá trớn lại bò ngược lên.
| Sương che kín cả hai bên,
| Chân còn thấy dốc, chưa nên ngồi chờ.
:::

## Cây gậy cho biết gì

Giếng ở điểm $(0;\ 0)$. Ba người xuất phát từ $(4;\ 1)$, tức là cách giếng $400$ mét về phía đông và $100$ mét về phía bắc. Độ cao so với giếng, lấy đơn vị $10$ mét, là

$$f(x,y)=\tfrac12\bigl(x^2+10y^2\bigr).$$

Ở chỗ xuất phát nó bằng $\frac12(16+10)=13$, vậy giếng nằm thấp hơn họ $130$ mét. Chúng ta biết công thức. Ba người trong sương thì không, và truyện này kể về chuyện đó.

Độ dốc về phía đông là $x$, độ dốc về phía bắc là $10y$. Ở đây, tại $(4;\ 1)$, chúng bằng $4$ và $10$. Vậy mũi tên chỉ hướng lên dốc nhất là $(4;\ 10)$, còn hướng xuống dốc nhất thì ngược lại, $(-4;\ -10)$. Cây gậy dò ra được chừng ấy: bốn phần dốc theo chiều này, mười phần theo chiều kia.

Cái giếng thì nó không dò ra. Từ chỗ xuất phát, giếng nằm theo hướng $(-4;\ -1)$, gần như hướng tây. Cây gậy lại bảo đi gần như hướng nam. Đó là vì thung lũng vừa dài vừa hẹp, sườn bên cạnh dốc hơn lòng thung lũng nhiều. Hướng xuống dốc nhất là hướng tốt nhất cho một quãng ngắn trước mặt, chứ nó không hứa gì về nơi sẽ đến.

![Hình 1. Thung lũng dài. Đường đứt dẫn đến giếng, mũi tên xanh là hướng mà cây gậy dò ra.](figs/01-vi.svg)

## Ba hệ số bước

Đi bao xa thì phải dừng lại dò tiếp? Ta chọn một số $t$, gọi là **hệ số bước**, nhân nó với các độ dốc, rồi đi ngược lại đúng chừng ấy:

$$\text{chỗ mới}=\text{chỗ cũ}-t\cdot\text{mũi tên}.$$

Như thế nơi nào dốc nhiều thì đi xa, nơi nào thoai thoải thì đi ít, nơi nào nằm ngang thì đứng yên. Với $t=0{,}1$, bước thứ nhất đưa từ $(4;\ 1)$ đến $(4-0{,}4;\ 1-1)=(3{,}6;\ 0)$, đúng chỗ mũi tên xanh trong Hình 1 kết thúc. Cách đi này gọi là **hạ gradient**.

Mỗi người chọn một hệ số và ai cũng chắc là mình đúng. Giáo sư Abel muốn cẩn thận nên lấy $t=0{,}01$. Alice lấy $t=0{,}1$. Oliver đang khát nên lấy $t=0{,}21$.

| Độ cao sau | 0 bước | 1 | 2 | 3 | 10 |
|---|---:|---:|---:|---:|---:|
| Giáo sư Abel, $t=0{,}01$ | 13 | 11,89 | 10,97 | 10,19 | 7,15 |
| Alice, $t=0{,}1$ | 13 | 6,48 | 5,25 | 4,25 | 0,97 |
| Oliver, $t=0{,}21$ | 13 | 11,04 | 10,44 | 10,80 | 33,71 |

Sau mười bước, giáo sư vẫn còn nghe tiếng ấm nước reo trong nhà. Alice chỉ còn cao hơn giếng khoảng mười mét. Oliver làm đúng như lời dặn, lúc nào cũng đi ngược mũi tên, vậy mà cậu đứng cao hơn giếng $337$ mét, cao hơn cả chỗ xuất phát đến hơn hai trăm mét. Cậu ngồi xuống cái xô, đòi sương mù phải giải thích.

![Hình 2. Cùng thung lũng, cùng quy tắc, ba hệ số bước. Đường đi của Oliver chỉ vẽ sáu bước đầu.](figs/02-vi.svg)

## Hai thừa số

Một bước đưa $x$ đến $x-tx=(1-t)x$, và đưa $y$ đến $y-10ty=(1-10t)y$. Vậy mỗi bước nhân hai tọa độ với hai thừa số cố định.

| Hệ số $t$ | thừa số của $x$: $1-t$ | thừa số của $y$: $1-10t$ | Chuyện gì xảy ra |
|---|---:|---:|---|
| 0,01 | 0,99 | 0,9 | cả hai đều co lại, nhưng chậm |
| 0,1 | 0,9 | 0 | một bước là hết sườn dốc |
| 0,2 | 0,8 | −1 | nhảy từ sườn này sang sườn kia mãi mãi |
| 0,21 | 0,79 | −1,1 | mỗi lần nhảy lại ra xa hơn trên sườn dốc |

Thừa số âm nghĩa là nhảy qua lòng thung lũng sang phía bên kia. Chuyện ấy không hại gì, miễn là chỗ đặt chân thấp hơn. Với thừa số $-1{,}1$, mỗi lần nhảy lại ra xa thêm một phần mười, và lúc đầu có nhỏ đến mấy thì nó cũng lớn lên mãi. Lúc đầu Oliver vẫn xuống được, vì $x$ của cậu co lại. Nhưng rồi sườn dốc thắng. Chỉ khi $y$ bằng $0$ ngay từ đầu thì mới không nhận ra điều đó. Vậy muốn đi từ đâu cũng về đến giếng thì cả hai thừa số phải nằm giữa $-1$ và $1$. Hướng dốc đặt điều kiện ngặt hơn: $1-10t>-1$ cho ta $t<\frac15$. Số $10$ ở đây là độ cong theo chiều ngang thung lũng. Độ cong càng lớn thì hệ số bước càng phải nhỏ.

Hướng thoai thoải phải chịu thiệt vì điều đó. Nếu tính theo thừa số chậm hơn trong hai thừa số thì hệ số nào tốt nhất? Khi $t$ tăng, $1-t$ giảm, có lợi cho $x$. Nhưng quá $0{,}1$ thì thừa số kia lại lớn dần về phía âm. Tốt nhất là khi hai thừa số bằng nhau, không kể dấu:

$$1-t=10t-1,\qquad t=\tfrac2{11},\qquad 1-t=\tfrac9{11}.$$

Với hệ số này, bước thứ nhất đưa đến $(\frac{36}{11};\ -\frac9{11})$. Sau mỗi bước chỉ còn $\frac9{11}$ quãng đường đến giếng, và sau bốn bước thì còn chưa đến một nửa. Nếu hai độ cong là $1$ và $100$ thay cho $1$ và $10$, tính tương tự được $\frac{99}{101}$, và phải $35$ bước mới bớt được một nửa quãng đường. Vậy điều làm cho việc đi xuống chậm là tỉ số giữa hai độ cong, nói cách khác, là thung lũng hẹp đến đâu so với chiều dài của nó.

![Hình 3. Độ cao sau mỗi bước. Mọi hệ số dưới 0,2 đều dẫn đến giếng, và 2/11 là tốt nhất cho thung lũng này.](figs/03-vi.svg)

![Hình 4. Hệ số bước tốt nhất trong một thung lũng hẹp và một thung lũng tròn hơn. Trong thung lũng hẹp, đường đi chạy từ sườn nọ sang sườn kia.](figs/04-vi.svg)

## Khi không biết độ cong

Trong sương thì chẳng ai biết độ cong. Nhưng có cây gậy và một cái máy đo độ cao là đủ cho một quy tắc khiêm tốn. Bắt đầu với một hệ số lớn, chẳng hạn $t=1$, rồi xem mình sẽ đặt chân xuống đâu. Độ dốc hứa với ta một điều. Mũi tên là $(4;\ 10)$, nên với một hệ số nhỏ $t$, ta đi $4t$ ngược với độ dốc $4$ và $10t$ ngược với độ dốc $10$. Như vậy ta phải xuống được khoảng

$$4\cdot4t+10\cdot10t=116t.$$

Nếu đất quả thật thấp đi ít nhất một phần mười chừng ấy thì ta bước. Nếu không, ta chia đôi hệ số rồi xem lại. Một phần mười là do ta tự chọn, lấy một phần khác cũng được.

| Hệ số $t$ | Sẽ đặt chân xuống | Độ cao ở đó | Không được quá $13-11{,}6t$ |
|---|---|---:|---:|
| $1$ | $(0;\ -9)$ | 405 | 1,4 |
| $\frac12$ | $(2;\ -4)$ | 82 | 7,2 |
| $\frac14$ | $(3;\ -1{,}5)$ | 15,75 | 10,1 |
| $\frac18$ | $(3{,}5;\ -0{,}25)$ | 6,44 | 11,55 |

Lần thử thứ tư thì được. Cách này gọi là **quay lui**. Việc chia đôi bao giờ cũng có lúc dừng, trừ ở nơi nằm ngang: với hệ số nhỏ, mặt đất giữ lời hứa gần như trọn vẹn, nên đến một lúc nào đó nó phải giữ được một phần mười. Độ dốc vốn nghĩa là vậy.

Còn bao giờ thì đến nơi? Chẳng mấy khi ta đứng đúng chỗ thấp nhất, trừ khi gặp may. Ta dừng khi các độ dốc nhỏ đến mức mình không cần bận tâm nữa, mà chỉ để múc một xô nước thì điều đó đến khá sớm.

## Ai bảo đó là chỗ thấp nhất?

Quy tắc dừng lại ở nơi đất nằm ngang. Nhưng cả chương này đã cho thấy nằm ngang thì chưa nói lên nhiều. Trên bản đồ quanh nhà gỗ, hai người có thể xuất phát rất gần nhau, một người ở $(0{,}9;\ 0{,}2)$, một người ở $(1{,}1;\ 0{,}2)$. Người thứ nhất đến chỗ trũng. Người thứ hai chạy xuống phía đông rồi ra khỏi bản đồ, nơi đất cứ xuống mãi. Còn ai xuất phát cách nhà gỗ đúng một kilômét về phía đông, ở $(1;\ -0{,}5)$, thì không thấy dốc về đông hay về tây, cứ đi thẳng về nam và đến đèo $(1;\ -1)$. Ở đó tấm ván nằm ngang. Người ấy dừng lại tìm giếng, trong khi hai bên đều có đất thấp hơn.

![Hình 5. Ba lối đi xuống trên bản đồ quanh nhà gỗ. Ở các vòng tròn nhỏ, tấm ván nằm ngang.](figs/05-vi.svg)

Trong thung lũng dài thì không thể như vậy, và cuộn dây cho thấy vì sao. Hai người đứng ở hai nơi tùy ý rồi kéo sợi dây căng giữa họ. Nếu dù hai người đứng ở đâu, dây cũng không bao giờ chui xuống dưới mặt đất, thì ta nói mặt đất ấy **lồi**, và độ cao của nó là một **hàm lồi**. Cẩn thận với chữ này: mặt đất lồi trông như lòng bát, chứ không như cái gò. Có sách phổ thông gọi dáng lòng bát là lõm và dáng cái gò là lồi, ngược hẳn với cách gọi ở đây, cũng là cách gọi ở đại học.

Trên mặt đất lồi, nơi nằm ngang luôn là nơi thấp nhất. Thử giả sử ở đâu đó có chỗ thấp hơn. Hãy căng dây từ nơi nằm ngang đến chỗ thấp hơn ấy. Sợi dây xuống đều ngay từ đầu, mà mặt đất thì phải ở sát dây hoặc ở dưới dây. Vậy đất cũng phải xuống ngay từ quãng đầu tiên, và ít ra cũng dốc bằng dây. Nhưng thế thì ở đầu dây đất đâu còn nằm ngang. Ở đây độ dốc tại một nơi duy nhất quyết định cho cả vùng, chẳng cần đến độ cong, vòng tròn hay hàng rào.

![Hình 6. Các tấm ván xanh nằm ngang. Bên trái, sợi dây ở phía trên mặt đất. Bên phải, dây xuyên qua quả đồi, và chỗ màu xanh không phải chỗ thấp nhất.](figs/06-vi.svg)

Thung lũng dài có lồi không? Với bình phương $x^2$ thì tính ra được. Căng dây giữa $a$ và $b$, khi đi được phần $s$ của quãng đường, dây cao hơn đất một khoảng là

$$(1-s)a^2+sb^2-\bigl((1-s)a+sb\bigr)^2=s(1-s)(a-b)^2,$$

mà số này không bao giờ âm. Cộng những mặt đất như vậy lại, hoặc nhân chúng với một số dương, sợi dây vẫn ở phía trên. Vậy thung lũng $\frac12x^2+5y^2$ là lồi. Mọi tổng bình phương các độ lệch cũng lồi, như với chín cây cọc: đi từ đầu dây này đến đầu dây kia, mỗi độ lệch thay đổi đều từ một số $a$ đến một số $b$, nên dòng tính ở trên đúng cho bình phương của nó. Khi các đạo hàm cấp hai liên tục, còn có một phép thử bằng độ cong: mặt đất lồi khi và chỉ khi ở mọi nơi không hướng nào có độ cong âm. Ở đây ta tạm tin điều đó. Cuốn sách một biến có chứng minh cho từng lối đi thẳng.

Cũng phải nói thêm một điều. Trên mặt đất lồi, nơi nằm ngang nào cũng tốt, nhưng chưa chắc đã có nơi nào nằm ngang. Mặt đất $e^x$ là lồi và cứ xuống mãi về phía tây. Còn xuống nhanh hay chậm là chuyện của hệ số bước, và ở đó các thung lũng hẹp vẫn khó chịu như thường.

## Con đường đã đi

![Hình 7. Quy tắc trong lớp lót mũ, viết ra cho đầy đủ.](figs/07-vi.svg)

Alice múc đầy xô rồi giật sợi dây, và một lúc sau, từ đầu dây bên kia, Oliver hiện ra. Giáo sư về đến nhà thì vừa kịp bữa tối. Ông đi lâu nhất mà cũng là người duy nhất không ngã lần nào. Ông khen hệ số bước của mình nhiều đến nỗi bác giữ nhà gỗ nhờ ông từ nay lo luôn việc lấy nước.

Thế là ba người theo cùng một quy tắc đã đến ba nơi rất khác nhau, chỉ vì một con số. Nếu không ai cho bạn biết độ cong của thung lũng, bạn sẽ chọn số nào?

## Bí mật toán học

> **Hạ gradient:** $\mathbf x_{k+1}=\mathbf x_k-t\,\nabla f(\mathbf x_k)$ với hệ số bước $t>0$.
>
> **Hệ số cố định trong thung lũng:** cho ma trận $H$ xác định dương và $f(\mathbf x)=\frac12\mathbf x^{\mathsf T}H\mathbf x$. Gọi $\lambda_{\min}$ và $\lambda_{\max}$ là trị riêng nhỏ nhất và lớn nhất của $H$ (trong thung lũng dài là hai độ cong $1$ và $10$). Xuất phát từ đâu cũng đi về $\mathbf 0$ khi và chỉ khi $0<t<2/\lambda_{\max}$. Hệ số cố định tốt nhất là $t=2/(\lambda_{\min}+\lambda_{\max})$, và thừa số của nó là $(\lambda_{\max}-\lambda_{\min})/(\lambda_{\max}+\lambda_{\min})$.
>
> **Hàm lồi:** $f\bigl((1-s)\mathbf a+s\mathbf b\bigr)\le(1-s)f(\mathbf a)+sf(\mathbf b)$ với mọi $\mathbf a,\mathbf b$ và mọi $s$ từ $0$ đến $1$.
>
> **Nằm ngang là thấp nhất:** nếu hàm lồi $f$ khả vi và $\nabla f(\mathbf a)=\mathbf 0$ thì $f(\mathbf a)$ là giá trị nhỏ nhất của $f$.

$\mathbf x_k$ là chỗ đứng sau $k$ bước, còn $\nabla f$ là mũi tên ghép từ các độ dốc ở đó. Các trị riêng của $H$ là độ cong theo chiều dọc và chiều ngang thung lũng. Đừng lẫn hệ số bước với độ dài của bước: quãng đường thật sự đi được là $t$ nhân với độ dài của mũi tên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hạ gradient | Cây gậy trong sương mù | Đi xuống mà không phải giải phương trình |
| Hệ số quá lớn | Oliver nhảy sang sườn bên kia | Giữ $t$ dưới 2 chia cho độ cong lớn nhất |
| Thung lũng hẹp | Từ sườn nọ sang sườn kia | Hiểu vì sao đi lâu |
| Quay lui | Chia đôi đến khi xuống đủ | Tìm hệ số khi không biết độ cong |
| Hàm lồi | Sợi dây căng phía trên mặt đất | Biết rằng nằm ngang là thấp nhất |

## Thử nghĩ xem

1. Trong thung lũng $\frac12(x^2+4y^2)$, những hệ số nào đưa về chỗ thấp nhất dù xuất phát từ đâu, và hệ số nào tốt nhất?
2. $x^2-y^2$ có lồi không? Bạn sẽ giữ hai đầu dây ở đâu?
3. Vì sao đi từ $(4;\ 1)$ với $t=0{,}1$ thì chỉ một bước là có $y=0$? Vậy $0{,}1$ có phải hệ số tốt nhất không?

::: {.answers}
**Lời giải.** 1. Hai thừa số là $1-t$ và $1-4t$. Cả hai nằm giữa $-1$ và $1$ khi $0<t<\frac12$. Tốt nhất là khi $1-t=4t-1$, tức là $t=\frac25$, với thừa số $\frac35$. 2. Không. Giữ hai đầu dây ở $(0;\ 1)$ và $(0;\ -1)$. Dây ở đâu cũng có độ cao $-1$, trong khi đất ở chính giữa có độ cao $0$. 3. Vì $1-10\cdot0{,}1=0$. Nhưng $0{,}1$ chưa phải hệ số tốt nhất: sau đó $x$ vẫn còn, với thừa số $0{,}9$, trong khi $\frac9{11}$ chỉ khoảng $0{,}82$.
:::

## Ghi chú lịch sử

**Sáu ẩn cho một thiên thể.** Ngày 18 tháng 10 năm 1847, Augustin-Louis Cauchy trình một bài ngắn lên Viện Hàn lâm ở Paris. Ông muốn tính quỹ đạo của một thiên thể, với sáu ẩn. Thời ấy người ta thường rút nhiều phương trình về một, và ông nhận xét rằng việc này lắm khi không làm được. Vì vậy ông có một đề nghị khác. Muốn $u=0$, $v=0$, $w=0$ cùng đúng thì đi tìm chỗ mà $u^2+v^2+w^2$ bằng $0$, và đi đến đó từ một điểm xuất phát, mỗi lần đi ngược các độ dốc một bội nhỏ $\theta$. Còn việc các giá trị có đến được giá trị nhỏ nhất hay không thì ông chỉ nhắc qua. Claude Lemaréchal, người kể lại chuyện này năm 2012, cho rằng phần ấy viết sơ sài, và nói thêm rằng Cauchy chỉ hứa trình bày các nguyên tắc.

*Nguồn: C. Lemaréchal, Cauchy and the Gradient Method, Documenta Mathematica, Extra Volume ISMP, 2012, trang 251 đến 254.*
