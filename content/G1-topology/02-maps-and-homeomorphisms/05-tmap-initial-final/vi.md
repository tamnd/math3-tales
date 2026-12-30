---
title: Hòn đảo chưa có tập mở
form: 2
---

Lá thư đến từ một hòn đảo có bốn ngôi nhà, hai ngọn hải đăng, và chẳng có lấy một tập mở. Người viết là ông gác đèn. Nhà cửa ông trông coi đâu ra đấy, ông viết, đèn đóm cũng vậy. Nhưng khách đến hỏi một cuộc đi dạo trên đảo có liên tục không thì ông chịu, vì chưa ai viết ra bản danh sách. Kính mong quý vị gửi cho một bản, và nếu được thì loại rẻ thôi.

Họ đáp chuyến tàu sáng. Oliver say sóng suốt dọc đường, nhưng lúc lên bờ thì cậu đã có sẵn câu trả lời.

## Mười bốn hàng rào của Oliver

Bốn ngôi nhà tên là $p$, $q$, $r$ và $s$. Từ bốn điểm lập được $16$ tập, và Oliver tuyên bố luôn rằng tập nào cũng mở. Thế thì mọi ánh xạ từ hòn đảo đến bất cứ đâu đều liên tục, vì có hỏi đến ảnh ngược nào thì tập ấy cũng có trong danh sách. Ở trên đảo, mỗi tập mở được đánh dấu bằng một hàng rào. Tập rỗng không cần rào, quanh cả hòn đảo đã có biển, nên còn lại $14$ hàng rào. Đến trưa thì dựng xong, và không ai sang nhà ai chơi được nữa. Bà chị của ông gác đèn ở nhà $s$ phải chuyền bát canh qua hàng rào.

Vậy đó là một câu trả lời đúng, nhưng đắt, và đem sang đảo nào cũng vẫn là câu ấy. Danh sách này không nói gì về *hòn đảo này*. Bà Weyla hỏi ở đây có thứ gì mà một bản danh sách nên tôn trọng. Ông gác đèn chỉ lên hai ngọn đèn của mình.

## Hai ngọn đèn đòi gì

Đèn đỏ thì nhà $p$ và $q$ nhìn thấy, đèn xanh thì nhà $q$ và $r$ nhìn thấy. Từ nhà $s$ không thấy đèn nào. Vậy mỗi ngọn đèn là một ánh xạ từ các ngôi nhà đến một không gian nhỏ có hai điểm, *thấy* và *không thấy*. Đứng riêng một mình thì chỉ điểm thứ nhất là mở. Ai đang thấy đèn thì nhích một chút xíu vẫn còn thấy. Nhưng ai không thấy thì có khi đang đứng ngay sát mép, chỉ một bước nhỏ nhất là đèn hiện ra.

![Hình 1. Hòn đảo. Đang thấy đèn mà nhích đi rất ít thì vẫn thấy, nên vùng sáng được vẽ bằng mép đứt.](figs/01-vi.svg)

Muốn đèn đỏ là một ánh xạ liên tục thì ảnh ngược của *thấy* phải mở. Đó là $\{p,q\}$. Cũng như thế, đèn xanh đòi $\{q,r\}$. Hai ngọn đèn không đòi gì thêm. Nhưng danh sách tập mở có luật của mình: có hai tập nào thì có cả phần chung và cả phần gộp của hai tập ấy, còn tập rỗng và toàn bộ thì lúc nào cũng có mặt. Phần chung là $\{q\}$, phần gộp là $\{p,q,r\}$.

| Tập | Vì sao có trong danh sách |
|---|---|
| $\{p,q\}$ và $\{q,r\}$ | hai ngọn đèn đòi |
| $\{q\}$ | phần chung của hai tập |
| $\{p,q,r\}$ | hai tập gộp lại |
| $\varnothing$ và cả hòn đảo | danh sách nào cũng có |

Thế là xong: lấy hai tập nào trong sáu tập này thì phần chung và phần gộp cũng lại nằm trong sáu tập. Mọi danh sách làm cho cả hai ngọn đèn liên tục đều phải chứa sáu tập ấy. Có $25$ danh sách như vậy, và danh sách của Oliver dài nhất. Ngắn nhất là danh sách này. Đó gọi là **tô pô khởi đầu** của hai ánh xạ, và người ta nói đó là tô pô *thô nhất*. Thô nghĩa là ít tập mở, còn *mịn* nghĩa là nhiều. Hai tập mà hai ngọn đèn đòi là một tiền cơ sở, vì các tập còn lại đều làm ra từ hai tập ấy.

![Hình 2. Bên trái là sáu tập mở của danh sách ngắn. Bên phải là cả mười sáu tập của danh sách dài. Ô tô màu là ngôi nhà thuộc tập ấy.](figs/02-vi.svg)

Mười hàng rào được dỡ đi. Còn lại bốn, và bà chị ở nhà $s$ không có hàng rào nào cho riêng mình. Như thế là phải. Nhờ hai ngọn đèn, ta phân biệt được $p$, $q$ và $r$ với nhau, còn tập mở nào chứa $s$ thì cũng là cả hòn đảo. Ngôi nhà không nhìn thấy gì thì không có quyền được tách riêng ra.

::: {.verse}
**Bài hát của ông gác đèn**

| Đèn đỏ soi nhà, soi núi cao,
| Đèn xanh soi vịnh, sóng xôn xao.
| Tôi không rào giậu, không biên chép,
| Cứ hỏi đèn xem đã thấy nào.
|
| Ai thấy hai đèn, ấy giữa làng,
| Ai nhìn chỉ thấy tối mênh mang
| Thì sang gõ cửa nhà bà chị,
| Canh nóng đang chờ khách ghé ngang.
:::

## Người khách và hai tấm bưu thiếp

Sao phải mất công tìm một danh sách *ngắn*? Buổi chiều, có một người khách đi từ $p$ qua $q$ đến $r$. Ông khởi hành lúc 12 giờ trưa và đến nơi lúc 3 giờ. Một cuộc đi dạo là một ánh xạ $g$ từ thời gian đến hòn đảo. Ánh xạ này có liên tục không? Đáng lẽ phải thử cả sáu tập trong danh sách. Nhưng người khách nói rằng dọc đường ông đã gửi hai tấm bưu thiếp, một tấm về đèn đỏ và một tấm về đèn xanh.

- "Thấy đèn đỏ từ 12 giờ đến ngay trước 2 giờ."
- "Thấy đèn xanh từ ngay sau 1 giờ đến 3 giờ."

Cả hai quãng đều mở trong thời gian từ 12 giờ đến 3 giờ. Ở hai đầu chẳng thiếu gì, vì trước 12 giờ và sau 3 giờ không có cuộc đi dạo nào. Vậy mỗi tấm bưu thiếp là một ánh xạ liên tục từ thời gian đến *thấy* và *không thấy*. Và chừng ấy là đủ rồi! Tập nào trong danh sách cũng được làm ra từ những thứ hai ngọn đèn đòi, bằng cách lấy phần chung và gộp lại, và quãng thời gian ở trong tập ấy cũng làm ra từ hai tấm bưu thiếp theo đúng cách đó. Chẳng hạn, ông ở nhà $q$ khi cả hai tấm đều nói *thấy*: từ 1 giờ đến 2 giờ, không kể hai đầu.

![Hình 3. Hai cuộc đi dạo. Người khách thong thả có hai tấm bưu thiếp với những quãng mở. Người khách vội thấy cả hai đèn đúng lúc 1 giờ và đúng lúc 2 giờ.](figs/03-vi.svg)

Người khách thứ hai là một bà đang vội. Đúng 2 giờ bà vẫn còn ở nhà $q$ và rời đi ngay lúc ấy. Trên bưu thiếp của bà ghi "Thấy đèn đỏ từ 12 giờ đến 2 giờ, *kể cả* lúc 2 giờ". Quãng này không mở, vì sau 2 giờ bà không thấy đèn nữa. Cuộc đi dạo của bà bị rách, và chỉ một tấm bưu thiếp đã đủ cho thấy điều đó.

Vậy đây là quy tắc, và quy tắc này đúng với mọi tô pô khởi đầu: *một ánh xạ đi vào không gian là liên tục khi và chỉ khi từng tấm bưu thiếp của ánh xạ ấy liên tục*. Lý do cũng viết vừa một tấm bưu thiếp. Những gì $g$ đưa vào $f^{-1}(V)$ cũng là những gì $f\circ g$ đưa vào $V$.

Còn danh sách của Oliver? Ở đó $\{p\}$ cũng mở. Người khách thong thả ở nhà $p$ từ 12 giờ đến 1 giờ, kể cả lúc 1 giờ. Quãng này không mở, và ngay cả cuộc đi dạo ấy cũng thành ra rách. Danh sách có nhiều tập hơn thì đi ra khỏi không gian một cách liên tục dễ hơn, mà đi vào thì khó hơn. Danh sách ngắn cho vào mọi người khách mà hai ngọn đèn cho vào.

## Bàn cờ làm từ con đường

Ông gác đèn còn một mong muốn nữa. Buổi tối ông hay chơi một trò trên chiếc bàn cờ có ba ô: $L$ là đoạn đường ven biển bên trái cây cầu, $M$ là cây cầu, $R$ là đoạn đường bên phải. Hãy coi con đường là đường thẳng gồm mọi số. Cây cầu hẹp đến nỗi chỉ là vị trí $0$. Vậy con đường được cuộn lại thành ba điểm. Những tập ô nào sẽ mở?

Lần này ánh xạ cho trước không đi ra khỏi không gian mới mà đi *vào*, từ con đường đến bàn cờ. Gọi ánh xạ ấy là $k$. Và bây giờ mọi thứ đảo ngược. Oliver đã rút được bài học, bèn đề nghị danh sách ngắn nhất, chỉ có $\varnothing$ và cả bàn cờ. Với danh sách ấy thì $k$ chắc chắn liên tục, và một lần nữa đó là câu trả lời không nói lên điều gì. Ở đây phải tìm danh sách *dài nhất* mà $k$ còn chịu được. Tìm ra không khó. Với mỗi tập ô, hãy nhìn con đường và hỏi xem những vị trí dẫn đến đó có làm thành một tập mở không.

| Tập ô | Các vị trí trên con đường | Mở? |
|---|---|:-:|
| $\{L\}$ | mọi $x<0$ | có |
| $\{R\}$ | mọi $x>0$ | có |
| $\{L,R\}$ | mọi $x$ trừ $0$ | có |
| $\{M\}$ | chỉ có $0$ | không |
| $\{L,M\}$ | mọi $x\le0$ | không |
| $\{M,R\}$ | mọi $x\ge0$ | không |

Thêm $\varnothing$ và cả bàn cờ, ta có năm tập mở. Khỏi phải kiểm tra xem năm tập này có theo đúng luật của một danh sách không, vì ảnh ngược tôn trọng phần gộp và phần chung. Không thêm được tập nào nữa, vì thêm thì $k$ sẽ rách. Danh sách này gọi là **tô pô cuối** của ánh xạ $k$, và đó là tô pô *mịn nhất* mà $k$ còn liên tục.

![Hình 4. Con đường được cuộn lại thành ba ô. Cây cầu không có tập mở riêng, vì vị trí của cầu trên con đường không có chút chỗ nào quanh mình.](figs/04-vi.svg)

Ô $M$ thật lạ. Tập mở nào chứa ô này thì cũng chứa hết thảy. Ô $M$ nằm cạnh $L$ và cạnh $R$, dù chẳng ai vẽ một nét nào nối ba ô với nhau. Con đường đã bảo cho bàn cờ biết ai là hàng xóm của ai.

Danh sách này cũng có một phép thử, dành cho những ánh xạ đi *ra* khỏi bàn cờ. Ông gác đèn muốn treo một chiếc chuông trên vài ô: ai đứng ở đó thì nghe thấy. Với *nghe thấy* cũng như với *thấy*. Nếu chỉ nghe được chuông ở ô $L$ thì trên con đường, nghe được chuông tại mọi $x<0$, đó là một tập mở, và mọi sự ổn cả. Nếu chỉ nghe được ở ô $M$ thì trên con đường, nghe được tại $0$ mà không nghe được ở bất cứ vị trí nào bên cạnh. Ánh xạ này rách trên con đường, nên cũng rách trên bàn cờ. *Một ánh xạ đi ra khỏi không gian là liên tục khi và chỉ khi ánh xạ ấy liên tục trên từng con đường dẫn vào.*

## Hai kiến trúc sư trong một người

::: {.verse}
**Ít và nhiều**

| Đường từ trong tỏa ra ngoài,
|     Đường đòi gì viết, đừng dài thêm chi.
| Đường từ ngoài đổ vào thì
|     Viết cho kỳ hết những gì còn mang.
|
| Liệt kê tất cả, dễ dàng,
|     Hoặc không gì cả, nhẹ nhàng xiết bao.
| Nhưng đường chẳng hỏi câu nào
|     Thì danh sách ấy biết bao giờ dùng.
:::

Bà Weyla vẽ cả hai bản cạnh nhau trên một tờ giấy, vì kiến trúc sư có thể bắt đầu từ những khung cửa sổ, cũng có thể bắt đầu từ những con đường. Alice nhận ra cô đã gặp cả hai bản vẽ này từ trước. Ở truyện 2.2, một phần $A$ của không gian được nhận danh sách bằng cách cắt, $U\cap A$. Đó là một tô pô khởi đầu: ánh xạ duy nhất cho trước là ánh xạ đặt phần ấy về đúng chỗ cũ, và những gì ánh xạ này đòi chính là các tập ấy. Bức tường của truyện 2.4 với các hình chữ nhật mở cũng thuộc loại này. Ở đó cho trước hai ánh xạ, phép chiếu xuống đường ngang và phép chiếu sang đường đứng, và mỗi phép chiếu đòi những dải. Phần chung của một dải đứng và một dải ngang là một hình chữ nhật. Còn ai dán hai đầu một dải lại thành chiếc vòng thì có một ánh xạ đi *vào* vật mới, và sẽ lấy tô pô cuối.

| | Tô pô khởi đầu | Tô pô cuối |
|---|---|---|
| Các ánh xạ cho trước | đi ra khỏi không gian mới | đi vào không gian mới |
| Câu trả lời quá dễ dãi | tập nào cũng mở | chỉ có $\varnothing$ và toàn bộ |
| Ta lấy | danh sách thô nhất dùng được | danh sách mịn nhất dùng được |
| Nhờ đó thử được | ánh xạ đi vào không gian | ánh xạ đi ra khỏi không gian |
| Ví dụ | một phần, bức tường từ hai đường | dán lại và cuộn lại |

![Hình 5. Bên trái, hai ngọn đèn ở phía ra, và một người khách đi vào. Bên phải, các con đường dẫn vào, và một ánh xạ đi ra.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Một không gian nhận danh sách từ các ánh xạ như thế nào.](figs/06-vi.svg)

Ông gác đèn trả công bằng một túi đường, vì trên đảo không có thứ tiền nào khác. Túi thủng một lỗ. Thế là một vệt trắng mảnh chạy từ bến tàu của đảo đến tận bếp nhà bà Weyla, chỉ đứt ở quãng biển, và lúc mở túi thì còn đúng một viên. Alice vẫn nghĩ về người khách. Ông đi từ nhà này sang nhà kia, và với chuyện ấy thì bản danh sách là đủ. Nhưng có những cuộc đi không bao giờ dứt, một bước, rồi một bước, rồi lại một bước. Bản danh sách có nói được một cuộc đi như thế sẽ tới đâu không?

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
| Tô pô cuối | Con đường cuộn lại thành bàn cờ | Cho danh sách khi các ánh xạ đi vào |
| Mịn nhất | Viết đến khi thêm một dòng nữa là rách | Không bỏ phí gì mà ánh xạ còn chịu được |
| Thử ánh xạ đi ra | Chiếc chuông trên bàn cờ | Thử trên con đường, khỏi thử trên vật mới |

## Thử nghĩ xem

1. Trời có sương, chỉ còn đèn đỏ sáng. Hòn đảo bây giờ nhận danh sách nào? Nhờ danh sách ấy có còn phân biệt được $p$ với $q$ không?
2. Con đường ven biển được cắt tại $0$ thành hai ô thôi, $A$ gồm mọi $x<0$ và $B$ gồm mọi $x\ge0$. Trong tô pô cuối, những tập ô nào mở?
3. Trên một hòn đảo khác chẳng có ngọn hải đăng nào, và chẳng con đường nào dẫn đến một bàn cờ khác. Danh sách thô nhất làm cho mọi ánh xạ cho trước liên tục là danh sách nào, và danh sách mịn nhất là danh sách nào?

::: {.answers}
**Lời giải.** 1. Danh sách gồm $\varnothing$, $\{p,q\}$ và cả hòn đảo. Không tập mở nào chứa một trong hai nhà $p$ và $q$ mà không chứa nhà kia, nên không còn phân biệt được hai nhà, cũng như không phân biệt được $r$ với $s$. 2. $\{A\}$ mở, vì mọi $x<0$ làm thành một tập mở. $\{B\}$ không mở, vì tại $0$ thì bên trái hết chỗ. Thêm $\varnothing$ và cả bàn cờ, ta có ba tập mở. Đó cũng là danh sách của *thấy* và *không thấy*. 3. Nếu không ánh xạ nào đòi gì thì danh sách thô nhất chỉ có $\varnothing$ và cả hòn đảo. Nếu không con đường nào phải chịu gì thì danh sách mịn nhất có đủ mọi tập.
:::

## Ghi chú lịch sử

**Những tập mở khổng lồ.** Nên chọn tập mở thế nào cho tích của vô hạn không gian? Đến năm 1926, Andrey Tikhonov, khi ấy còn là sinh viên, đã tìm ra câu trả lời, và đó chính là tô pô khởi đầu của mọi phép chiếu. Thầy của ông là Pavel Aleksandrov về sau kể lại rằng mình đã nghi ngờ đề nghị ấy đến mức nào. Các tập mở có vẻ quá lớn: mỗi tập chỉ ràng buộc hữu hạn tọa độ trong số vô hạn tọa độ. Một danh sách như thế liệu có nắm được chút gì của cái tích không? Hóa ra đó đúng là danh sách phải tìm. Các ngọn đèn không đòi nhiều hơn, và nhờ danh sách ngắn ta thử được các ánh xạ đi vào tích theo từng tọa độ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Andrei Nikolaevich Tikhonov", MacTutor.*

**Một cái tên.** Kiến trúc sư Weyla là nhân vật tưởng tượng. Nhưng có một nhà toán học thật tên là Hermann Weyl, sống từ năm 1885 đến năm 1955. Cuốn sách năm 1913 của ông về ý tưởng mặt Riemann đã nối giải tích, hình học và tô pô lại với nhau. Một mặt thuộc loại ấy được ghép từ những mảnh nhỏ của mặt phẳng. Tô pô cuối trong truyện này là quy tắc chung cho việc ghép: các mảnh quyết định tập nào mở trong toàn thể.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Hermann Klaus Hugo Weyl", MacTutor.*
