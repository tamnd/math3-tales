---
title: Hòn đảo chưa có tập mở
form: 2
quote: "Canh tạm chuyền qua hàng rào, chờ em trai tôi kiếm được tô pô khá hơn."
by: "Giấy dán ở nhà s, chữ của bà chị"
---

Lá thư đến từ một hòn đảo có bốn ngôi nhà, hai ngọn hải đăng, và chẳng có lấy một tập mở. Người viết là ông gác đèn. Nhà cửa ông trông coi đâu ra đấy, ông viết, đèn đóm cũng vậy. Nhưng khách đến hỏi một cuộc đi dạo trên đảo có liên tục không thì ông chịu, vì chưa ai viết ra bản danh sách. Kính mong quý vị gửi cho một bản, và nếu được thì loại rẻ thôi.

Bà Weyla, giáo sư và hai bạn nhỏ đáp chuyến tàu sáng. Oliver say sóng suốt dọc đường, nhưng lúc lên bờ thì cậu đã có sẵn câu trả lời.

## Mười bốn hàng rào của Oliver

Bốn ngôi nhà tên là $p$, $q$, $r$ và $s$, và với bản danh sách của ta, hòn đảo chỉ có đúng bốn điểm ấy. Ai ở trên đảo thì ở một trong bốn nhà, đi tiếp thì sang nhà khác. Những gì nằm giữa các nhà không tính. Từ bốn điểm lập được $16$ tập, và Oliver tuyên bố luôn rằng tập nào cũng mở. Thế thì mọi ánh xạ từ hòn đảo đến bất cứ đâu đều liên tục, vì có hỏi đến ảnh ngược nào thì tập ấy cũng có trong danh sách. Ở trên đảo, mỗi tập mở được đánh dấu bằng một hàng rào. Tập rỗng không cần rào, quanh cả hòn đảo đã có biển, nên còn lại $14$ hàng rào. Đến trưa thì dựng xong, và không ai sang nhà ai chơi được nữa. Bà chị ông gác đèn, ở nhà $s$, phải chuyền bát canh qua hàng rào.

Câu trả lời thì đúng, nhưng đắt, và đem sang đảo nào cũng vẫn là câu ấy. Bà Weyla hỏi ở đây có thứ gì mà một bản danh sách nên tôn trọng. Ông gác đèn chỉ lên hai ngọn đèn của mình.

## Hai ngọn đèn đòi gì

Đèn đỏ thì nhà $p$ và $q$ nhìn thấy, đèn xanh thì nhà $q$ và $r$ nhìn thấy. Từ nhà $s$ không thấy đèn nào. Vậy mỗi ngọn đèn là một ánh xạ từ các ngôi nhà đến một không gian nhỏ có hai điểm, *thấy* và *không thấy*. Trong không gian nhỏ ấy, tập nào mở? Ông gác đèn biết điều này từ những buổi tối ngoài bãi cỏ. Ở đó, ai đang thấy đèn thì nhích một chút xíu vẫn còn thấy. Nhưng ai không thấy thì có khi đang đứng ngay sát mép, chỉ một bước nhỏ nhất là đèn hiện ra. Vậy trong hai điểm ấy, chỉ tập {*thấy*} là mở, còn {*không thấy*} thì không.

![Hình 1. Hòn đảo và bãi cỏ. Đang thấy đèn mà nhích đi rất ít thì vẫn thấy, nên vùng sáng được vẽ bằng mép đứt. Trong danh sách của ta chỉ tính bốn ngôi nhà.](figs/01-vi.svg)

Muốn đèn đỏ là một ánh xạ liên tục thì ảnh ngược của *thấy* phải mở. Đó là $\{p,q\}$. Cũng như thế, đèn xanh đòi $\{q,r\}$. Hai ngọn đèn không đòi gì thêm. Nhưng danh sách tập mở có luật của mình: có hai tập nào thì có cả phần chung và cả phần gộp của hai tập ấy, còn tập rỗng và toàn bộ thì lúc nào cũng có mặt. Phần chung là $\{q\}$, phần gộp là $\{p,q,r\}$.

| Tập | Vì sao có trong danh sách |
|---|---|
| $\{p,q\}$ và $\{q,r\}$ | hai ngọn đèn đòi |
| $\{q\}$ | phần chung của hai tập |
| $\{p,q,r\}$ | hai tập gộp lại |
| $\varnothing$ và cả hòn đảo | danh sách nào cũng có |

Thế là xong: lấy hai tập nào trong sáu tập này thì phần chung và phần gộp cũng lại nằm trong sáu tập. Mọi danh sách làm cho cả hai ngọn đèn liên tục đều phải chứa sáu tập ấy. Còn lại mười tập, thêm vài tập hay không thêm tập nào cũng được, thế là có $2^{10}=1024$ cách thử. Máy tính đã thử hết, và $25$ cách theo đúng luật. Trong $25$ danh sách ấy, danh sách của Oliver dài nhất, và ngắn nhất là danh sách này. Đó gọi là **tô pô khởi đầu** của hai ánh xạ, và người ta nói đó là tô pô *thô nhất*. Thô nghĩa là ít tập mở, còn *mịn* nghĩa là nhiều. Hai tập mà hai ngọn đèn đòi là một tiền cơ sở, vì các tập còn lại đều làm ra từ hai tập ấy.

![Hình 2. Bên trái là sáu tập mở của danh sách ngắn. Bên phải là cả mười sáu tập của danh sách dài. Ô tô màu là ngôi nhà thuộc tập ấy.](figs/02-vi.svg)

Mười hàng rào được dỡ đi. Còn lại bốn, và bà chị ở nhà $s$ không có hàng rào nào cho riêng mình. Như thế là phải. Nhờ hai ngọn đèn, ta phân biệt được $p$, $q$ và $r$ với nhau, còn tập mở nào chứa $s$ thì cũng là cả hòn đảo. Từ nhà $s$ không nhìn thấy gì, nên danh sách cũng chẳng có gì để nói riêng về nhà ấy.

::: {.verse}
**Bài hát của ông gác đèn**

| Đèn đỏ soi nhà, soi núi cao,
| Đèn xanh soi vịnh, sóng xôn xao.
| Tôi không rào giậu, không biên chép,
| Cứ hỏi từng nhà thấy ngọn nào.
|
| Ai thấy hai đèn, ấy giữa làng,
| Ai nhìn chỉ thấy tối mênh mang
| Thì sang gõ cửa nhà bà chị,
| Canh nóng đang chờ khách ghé ngang.
:::

## Người khách và hai tấm bưu thiếp

Sao phải mất công tìm một danh sách *ngắn*? Buổi chiều, khi rào đã dỡ, có một người khách đi từ $p$ qua $q$ đến $r$. Ông khởi hành lúc 12 giờ trưa và đến nơi lúc 3 giờ. Một cuộc đi dạo là một ánh xạ $g$ từ thời gian đến hòn đảo. Ánh xạ này có liên tục không? Đáng lẽ phải thử cả sáu tập trong danh sách. Nhưng người khách nói rằng dọc đường ông đã gửi hai tấm bưu thiếp, một tấm về đèn đỏ và một tấm về đèn xanh.

- "Thấy đèn đỏ từ 12 giờ đến ngay trước 2 giờ."
- "Thấy đèn xanh từ ngay sau 1 giờ đến 3 giờ."

Cả hai quãng đều mở trong thời gian từ 12 giờ đến 3 giờ. Ở hai đầu chẳng thiếu gì, vì trước 12 giờ và sau 3 giờ không có cuộc đi dạo nào. Vậy mỗi tấm bưu thiếp là một ánh xạ liên tục từ thời gian đến *thấy* và *không thấy*. Và chừng ấy là đủ rồi! Tập nào trong danh sách cũng được làm ra từ những thứ hai ngọn đèn đòi, bằng cách lấy phần chung và gộp lại, và quãng thời gian ở trong tập ấy cũng làm ra từ hai tấm bưu thiếp theo đúng cách đó. Chẳng hạn, ông ở nhà $q$ khi cả hai tấm đều nói *thấy*: từ 1 giờ đến 2 giờ, không kể hai đầu.

![Hình 3. Hai cuộc đi dạo. Người khách thong thả có hai tấm bưu thiếp với những quãng mở. Người khách vội thấy cả hai đèn đúng lúc 1 giờ và đúng lúc 2 giờ.](figs/03-vi.svg)

Người khách thứ hai là một bà đang vội. Đúng 2 giờ bà vẫn còn ở nhà $q$ và rời đi ngay lúc ấy. Trên bưu thiếp của bà ghi "Thấy đèn đỏ từ 12 giờ đến 2 giờ, *kể cả* lúc 2 giờ". Quãng này không mở, vì ngay sau 2 giờ bà không thấy đèn nữa. Với đèn xanh, chuyện cũng thế vào lúc 1 giờ. Cuộc đi dạo của bà bị rách, và chỉ cần một trong hai tấm bưu thiếp đã đủ cho thấy điều đó.

Vậy đây là quy tắc, và quy tắc này đúng với mọi tô pô khởi đầu: *một ánh xạ đi vào không gian là liên tục khi và chỉ khi từng tấm bưu thiếp của ánh xạ ấy liên tục*. Lý do cũng viết vừa một tấm bưu thiếp. Gọi $f$ là một ngọn đèn, khi ấy $f\circ g$ là tấm bưu thiếp về ngọn đèn này, và gọi $V$ là tập mở {*thấy*}. Thế thì $f^{-1}(V)$ là tập những nhà thấy đèn. Cuộc đi dạo $g$ đang ở một trong các nhà ấy đúng vào lúc bưu thiếp nói *thấy*.

Còn danh sách của Oliver? Ở đó $\{p\}$ cũng mở. Người khách thong thả ở nhà $p$ từ 12 giờ đến 1 giờ, kể cả lúc 1 giờ. Quãng này không mở, và ngay cả cuộc đi dạo ấy cũng thành ra rách. Ngược lại, có dựng thêm ngọn đèn thứ ba nào đi nữa, kể cả ngọn đèn mà chỉ nhà $s$ thấy, thì với danh sách của Oliver nó vẫn liên tục. Danh sách càng dài thì ánh xạ đi ra càng dễ liên tục, còn ánh xạ đi vào càng khó. Vậy mấy hàng rào kia quả thật đã ngăn khách.

## Bàn cờ làm từ con đường

Ông gác đèn còn một mong muốn nữa. Buổi tối, hai chị em ông hay chơi một trò tự nghĩ ra: mỗi người đẩy một quân cờ dọc đường ven biển, ai qua cầu trước thì thắng. Bàn cờ có ba ô: $T$ là đoạn đường bên trái cây cầu, $C$ là cây cầu, $P$ là đoạn đường bên phải. Hãy coi con đường là đường thẳng gồm mọi số. Cây cầu hẹp đến nỗi chỉ là vị trí $0$. Vậy cả con đường gom lại còn ba điểm. Những tập ô nào sẽ mở?

Lần này ánh xạ cho trước không đi ra khỏi không gian mới mà đi *vào*, từ con đường đến bàn cờ. Gọi ánh xạ ấy là $k$. Oliver đã rút được bài học, bèn đề nghị danh sách ngắn nhất, chỉ có $\varnothing$ và cả bàn cờ. Với danh sách ấy thì $k$ chắc chắn liên tục, và một lần nữa đó là câu trả lời không nói lên điều gì. Ở đây phải tìm danh sách *dài nhất* mà $k$ còn chịu được. Tìm ra không khó. Với mỗi tập ô, hãy nhìn con đường và hỏi xem những vị trí dẫn đến đó có làm thành một tập mở không.

| Tập ô | Các vị trí trên con đường | Mở? |
|---|---|:-:|
| $\{T\}$ | mọi $x<0$ | có |
| $\{P\}$ | mọi $x>0$ | có |
| $\{T,P\}$ | mọi $x$ trừ $0$ | có |
| $\{C\}$ | chỉ có $0$ | không |
| $\{T,C\}$ | mọi $x\le0$ | không |
| $\{C,P\}$ | mọi $x\ge0$ | không |

Thêm $\varnothing$ và cả bàn cờ, ta có năm tập mở. Khỏi phải kiểm tra xem năm tập này có theo đúng luật của một danh sách không, vì ảnh ngược tôn trọng phần gộp và phần chung. Không thêm được tập nào nữa, vì thêm thì $k$ sẽ rách. Danh sách này gọi là **tô pô cuối** của ánh xạ $k$, và đó là tô pô *mịn nhất* mà $k$ còn liên tục.

![Hình 4. Con đường gom lại thành ba ô. Cây cầu không có tập mở riêng, vì trên con đường, cầu chỉ là một vị trí, không có khoảng nào quanh mình.](figs/04-vi.svg)

Ô $C$ thật lạ. Tập mở nào chứa ô này thì cũng chứa hết thảy. Vậy ô $C$ nằm cạnh $T$ và cạnh $P$, y như cây cầu trên con đường.

Danh sách này cũng có một phép thử, dành cho những ánh xạ đi *ra* khỏi bàn cờ. Trong trò chơi ấy phải có tiếng chuông reo khi quân cờ đứng ở một số ô, mà ông gác đèn chưa quyết là những ô nào. Nghe chuông cũng thử như thấy đèn. Nếu chỉ nghe được chuông ở ô $T$ thì trên con đường, nghe được chuông tại mọi $x<0$. Tập này mở, thế là xong. Nếu chỉ nghe được ở ô $C$ thì trên con đường, nghe được tại $0$ mà không nghe được ở bất cứ vị trí nào bên cạnh. Ánh xạ này rách trên con đường, nên cũng rách trên bàn cờ. *Một ánh xạ đi ra khỏi không gian là liên tục khi và chỉ khi ánh xạ ấy liên tục trên từng con đường dẫn vào.*

## Hai kiến trúc sư trong một người

::: {.verse}
**Ít và nhiều**

| Đường từ trong tỏa ra ngoài,
|     Đường đòi gì viết, đừng dài thêm chi.
| Đường từ ngoài chạy vào, ghi
|     Cho kỳ đến lúc thêm gì cũng hư.
|
| Liệt kê tất cả, có dư,
|     Hoặc gần như chẳng viết, ừ cũng xong.
| Nhưng đèn không hỏi, đường không,
|     Đảo nào cũng thế thì trông được gì?
:::

Bà Weyla vẽ cả hai bản cạnh nhau trên một tờ giấy, vì kiến trúc sư có thể bắt đầu từ những khung cửa sổ, cũng có thể bắt đầu từ những con đường. Alice nhận ra cô đã gặp cả hai bản vẽ này từ trước. Ở truyện 2.2, một phần $A$ của không gian được nhận danh sách bằng cách cắt, $U\cap A$. Đó là một tô pô khởi đầu: ánh xạ duy nhất cho trước đưa mỗi điểm của phần ấy đến chính điểm ấy trong không gian, và những gì ánh xạ này đòi chính là các tập ấy. Bức tường của truyện 2.4 cũng thuộc loại này, với hai phép chiếu làm hai ngọn đèn.

Bản vẽ kia dành cho việc dán. Lấy một dải giấy từ $0$ đến $1$, có cả hai đầu, rồi dán hai đầu lại thành chiếc vòng. Dải giấy là con đường dẫn vào chiếc vòng, còn hai vị trí $0$ và $1$ thành một điểm, gọi là mối nối. Mảnh vòng từ mối nối đến $\frac14$, có mối nối và không có $\frac14$, có mở không? Hãy hỏi dải giấy. Ở đó, mảnh ấy gồm các vị trí từ $0$ đến trước $\frac14$, và cả vị trí $1$ đứng trơ trọi một mình, bên trái không có khoảng nào. Vậy mảnh ấy không mở. Nhưng thêm các vị trí giữa $\frac78$ và $1$ vào thì ổn. Tô pô cuối nói đúng điều ta đã gặp ở mối nối trong truyện 2.3: ai ngồi ở đó thì cần có khoảng trống cả hai bên.

| | Tô pô khởi đầu | Tô pô cuối |
|---|---|---|
| Các ánh xạ cho trước | đi ra khỏi không gian mới | đi vào không gian mới |
| Câu trả lời quá dễ dãi | tập nào cũng mở | chỉ có $\varnothing$ và toàn bộ |
| Ta lấy | danh sách thô nhất dùng được | danh sách mịn nhất dùng được |
| Nhờ đó thử được | ánh xạ đi vào không gian | ánh xạ đi ra khỏi không gian |
| Ví dụ | một phần của không gian, bức tường | chiếc vòng từ dải giấy, bàn cờ |

![Hình 5. Bên trái, hai ngọn đèn ở phía ra, và một người khách đi vào. Bên phải, các con đường dẫn vào, và một ánh xạ đi ra.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Một không gian nhận danh sách từ các ánh xạ như thế nào.](figs/06-vi.svg)

Ông gác đèn trả công bằng một túi đường viên, vì trên đảo không có thứ tiền nào khác. Túi thủng một lỗ. Thế là một vệt trắng mảnh chạy từ bến tàu của đảo đến tận bếp nhà bà Weyla, chỉ đứt ở quãng biển, và lúc mở túi thì còn đúng một viên đường. Alice vẫn nghĩ về người khách. Ông đi từ nhà này sang nhà kia, và với chuyện ấy thì bản danh sách là đủ. Nhưng có những cuộc đi không bao giờ dứt, một bước, rồi một bước, rồi lại một bước. Bản danh sách có nói được một cuộc đi như thế sẽ tới đâu không?

## Bí mật toán học

> **Tô pô khởi đầu:** cho $X$ là một tập và $f_i:X\to Y_i$ là các ánh xạ đến những không gian tô pô. Tô pô khởi đầu trên $X$ nhận các tập $f_i^{-1}(V)$ làm tiền cơ sở, với mọi $i$ và mọi tập mở $V$ trong $Y_i$. Đó là tô pô thô nhất để mọi $f_i$ đều liên tục.
>
> **Ánh xạ đi vào:** ánh xạ $g:Z\to X$ liên tục khi và chỉ khi mỗi $f_i\circ g$ liên tục.
>
> **Tô pô cuối:** cho $Y$ là một tập và $g_i:X_i\to Y$ là các ánh xạ từ những không gian tô pô. Trong tô pô cuối, $V$ mở khi và chỉ khi $g_i^{-1}(V)$ mở trong $X_i$ với mỗi $i$. Đó là tô pô mịn nhất để mọi $g_i$ đều liên tục.
>
> **Ánh xạ đi ra:** ánh xạ $h:Y\to Z$ liên tục khi và chỉ khi mỗi $h\circ g_i$ liên tục.
>
> Lý do cả hai lần đều là quy tắc cho hai ánh xạ nối nhau:
>
> $$g^{-1}\bigl(f_i^{-1}(V)\bigr)=(f_i\circ g)^{-1}(V),\qquad g_i^{-1}\bigl(h^{-1}(W)\bigr)=(h\circ g_i)^{-1}(W).$$

Cách đọc các ký hiệu: chữ $i$ nhỏ dùng để đếm các ánh xạ cho trước, và có thể có vô hạn ánh xạ. Trên đảo có hai, $f_1$ cho đèn đỏ và $f_2$ cho đèn xanh, còn $Y_1$ và $Y_2$ là không gian gồm *thấy* và *không thấy*. Bàn cờ chỉ có một ánh xạ $g_1=k$. Tô pô này thô hơn tô pô kia nếu mọi tập mở của tô pô này cũng mở trong tô pô kia, và khi ấy tô pô kia mịn hơn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tô pô khởi đầu | Hai ngọn đèn và bốn ngôi nhà | Cho danh sách khi các ánh xạ đi ra |
| Thô nhất | Mười bốn hàng rào, rồi còn bốn | Không đòi nhiều hơn các ánh xạ đòi |
| Thử ánh xạ đi vào | Hai tấm bưu thiếp | Thử cuộc đi dạo theo từng ngọn đèn |
| Tô pô cuối | Con đường gom lại thành bàn cờ | Cho danh sách khi các ánh xạ đi vào |
| Mịn nhất | Viết đến khi thêm một dòng nữa là rách | Không bỏ phí gì mà ánh xạ còn chịu được |
| Thử ánh xạ đi ra | Chiếc chuông trên bàn cờ | Thử trên con đường, khỏi thử trên vật mới |

## Thử nghĩ xem

1. Trời có sương, chỉ còn đèn đỏ sáng. Hòn đảo bây giờ nhận danh sách nào? Nhờ danh sách ấy có còn phân biệt được $p$ với $q$ không?
2. Con đường ven biển được cắt tại $0$ thành hai ô thôi, $A$ gồm mọi $x<0$ và $B$ gồm mọi $x\ge0$. Trong tô pô cuối, những tập ô nào mở?
3. Trên một hòn đảo khác chẳng có ngọn hải đăng nào, và chẳng con đường nào dẫn đến một bàn cờ khác. Danh sách thô nhất làm cho mọi ánh xạ cho trước liên tục là danh sách nào, và danh sách mịn nhất là danh sách nào?

::: {.answers}
**Lời giải.** 1. Danh sách gồm $\varnothing$, $\{p,q\}$ và cả hòn đảo. Không tập mở nào chứa một trong hai nhà $p$ và $q$ mà không chứa nhà kia, nên không còn phân biệt được hai nhà, cũng như không phân biệt được $r$ với $s$. 2. $\{A\}$ mở, vì mọi $x<0$ làm thành một tập mở. $\{B\}$ không mở, vì ngay bên trái $0$ không có vị trí nào thuộc $B$. Thêm $\varnothing$ và cả bàn cờ, ta có ba tập mở. Đó cũng là danh sách của *thấy* và *không thấy*. 3. Nếu không ánh xạ nào đòi gì thì danh sách thô nhất chỉ có $\varnothing$ và cả hòn đảo. Nếu không con đường nào phải chịu gì thì danh sách mịn nhất có đủ mọi tập.
:::

## Ghi chú lịch sử

**Những tập mở khổng lồ.** Nên chọn tập mở thế nào cho tích của vô hạn không gian? Một điểm của tích là một dãy tọa độ, mỗi không gian góp một tọa độ, cũng như một điểm trên tường là hai con số, còn phép chiếu giữ lại một tọa độ và bỏ các tọa độ khác. Đến năm 1926, Andrey Tikhonov, khi ấy còn là sinh viên, đã tìm ra câu trả lời, và đó chính là tô pô khởi đầu của mọi phép chiếu. Thầy của ông là Pavel Aleksandrov về sau kể lại rằng mình đã nghi ngờ đề nghị ấy đến mức nào. Các tập mở có vẻ quá lớn: mỗi tập chỉ ràng buộc hữu hạn tọa độ trong số vô hạn tọa độ. Một danh sách như thế liệu có nắm được chút gì của cái tích không? Hóa ra đó đúng là danh sách phải tìm. Các ngọn đèn không đòi nhiều hơn, và nhờ danh sách ngắn ta thử được các ánh xạ đi vào tích theo từng tọa độ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Andrei Nikolaevich Tikhonov", MacTutor.*

**Một cái tên.** Kiến trúc sư Weyla là nhân vật tưởng tượng. Nhưng có một nhà toán học thật tên là Hermann Weyl, sống từ năm 1885 đến năm 1955. Cuốn sách năm 1913 của ông về ý tưởng mặt Riemann đã nối giải tích, hình học và tô pô lại với nhau. Một mặt thuộc loại ấy được ghép từ những mảnh nhỏ của mặt phẳng. Tô pô cuối trong truyện này là quy tắc chung cho việc ghép: các mảnh quyết định tập nào mở trong toàn thể.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Hermann Klaus Hugo Weyl", MacTutor.*
