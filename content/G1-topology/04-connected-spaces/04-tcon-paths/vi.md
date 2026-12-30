---
title: Con đường rung
form: 2
quote: "Chưa có ai đi hết con đường của tôi mà quay lại phàn nàn."
by: "Viên kỹ sư của nhà vua"
---

Con dê đưa thư bốn mươi năm nay chưa trễ lần nào, và ông cụ bảo khổ là khổ ở chỗ ấy. Giá mà dê trễ một lần thì ông đã tự mình đi rồi. Thế là ông cứ ngồi ở mũi phía tây của hòn đảo hình lưỡi liềm, bà cụ ngồi ở mũi phía đông, và con dê đi đi về về ở giữa.

Cô bé Alice cho hai ông bà biết cả hòn đảo liền một mảnh. Bà cụ hỏi biết thế để làm gì. Không cắt đôi được thì được rồi, nhưng bà xỏ giày vào mà đi thì có đến nơi không? Cậu bé Oliver nghĩ hai câu hỏi ấy là một. Đã không có gì chia cắt hai chỗ thì còn gì ngăn được ta đi từ chỗ này sang chỗ kia?

## Đi theo đồng hồ

Trên đảo lưỡi liềm thì khỏi phải tranh luận, vì đã có con dê. Dê rời cửa nhà phía tây lúc đồng hồ chỉ $0$, và đứng trước cửa nhà phía đông lúc đồng hồ chỉ $1$. Vào bất cứ lúc nào ở giữa, ta cũng nói được dê đang ở đâu.

| Đồng hồ | Con dê ở đâu |
|---|---|
| $0$ | trước cửa nhà phía tây |
| $\frac14$ | ở chợ, đang nhai một cái mũ |
| $\frac12$ | ở bưu điện |
| $\frac34$ | lại ở chợ, vì cái mũ còn chiếc lông |
| $1$ | trước cửa nhà phía đông |

![Hình 1. Đường đi của con dê. Dê đứng lại, quay lui, đi cắt ngang lối cũ, nhưng không bao giờ rời đảo và không bao giờ nhảy. Màu đen là đường đến bưu điện, màu cam là đường đi sau đó.](figs/01-vi.svg)

Một bảng giờ như vậy gọi là một **đường đi**: một ánh xạ liên tục cho mỗi thời điểm của đồng hồ, từ $0$ đến $1$, ứng với một chỗ trong không gian. Liên tục nghĩa là thế này. Chọn một thời điểm, rồi vẽ một vùng quanh chỗ dê đang đứng, nhỏ bao nhiêu tùy ý. Trong một quãng thời gian đủ ngắn quanh thời điểm ấy, dê chưa ra khỏi vùng. Vậy đường đi không chỉ là nét vẽ trên bản đồ. Đường đi là cả chuyến đi, tính cả lúc đứng lại và lúc vòng vèo, và hai chuyến đi trên cùng một nét vẽ có thể là hai đường đi khác nhau. Một không gian gọi là **liên thông đường** nếu từ chỗ nào cũng có đường đi đến mọi chỗ khác.

Hai ông bà có con dê, và sai dê đến cửa nhà nào khác trên đảo cũng được. Hòn đảo liên thông đường, bà cụ cứ việc xỏ giày.

::: {.verse}
**Con dê đưa thư**

| Đúng giờ dê bước ra đi,
| Một giờ đã đến, mấy khi trễ tràng.
| Khi thì gặm lá ven làng,
| Quay lui, nằm nghỉ, đi ngang lối về.
| Thế nào cũng được, này dê,
| Nhảy thì không được, nhớ nghe, xin đừng!
:::

## Đã đến thăm được thì không cắt rời được

Điều Alice biết là hòn đảo **liên thông**: không chia được thành hai phần đều mở. Ta thử điều này bằng cờ. Mỗi chỗ cắm một lá cờ đỏ hoặc xanh, và quanh mỗi chỗ có một vùng nhỏ mà mọi lá cờ trong đó đều cùng màu với cờ ở chỗ ấy. Trong không gian liên thông thì cắm cờ như thế chỉ có thể ra một màu.

Có con dê thì chuyện này dễ thấy. Ta cắm cho mỗi thời điểm lá cờ của chỗ dê đang đứng lúc ấy. Quy tắc cũng đúng với các thời điểm, vì trong một quãng ngắn dê vẫn ở trong vùng nhỏ quanh chỗ ấy, nơi mọi lá cờ giống nhau. Nhưng thời gian từ $0$ đến $1$ là một đường không thủng chỗ nào, tức là liên thông. Vậy lá cờ lúc $1$ giống lá cờ lúc $0$, và hai cửa nhà cùng một màu cờ. Không gian nào liên thông đường thì cũng liên thông.

![Hình 2. Mỗi thời điểm cầm lá cờ của chỗ con dê đang đứng. Đồng hồ chỉ có thể có một màu cờ.](figs/02-vi.svg)

Trong thực tế, muốn chỉ ra một thứ liền một mảnh thì người ta hay làm như vậy. Trong hình tròn, trong quả cầu đặc, trên cả mặt phẳng, từ chỗ nào cũng đi thẳng được đến mọi chỗ khác. Chứng minh chỉ cần có thế.

Không gian mà lạ thì đường đi trông cũng lạ. Hãy lấy cái sảnh $H$ và cái tủ $C$ trong phòng bản đồ, với các tập mở là $\varnothing$, $\{H\}$ và $\{H,C\}$. Lúc $0$ ta ở trong tủ, còn mọi lúc sau đó ta ở ngoài sảnh. Nhìn thì như một cú nhảy. Nhưng thử kiểm tra xem. Vùng duy nhất quanh $C$ là cả xứ, nên ở lúc $0$ không có gì sai được. Còn những lúc ta ở trong $\{H\}$ là mọi thời điểm trừ $0$, và đó là một phần mở của đồng hồ. Vậy đây đúng là một đường đi, và xứ nhỏ này liên thông đường.

![Hình 3. Từ trong tủ ra sảnh. Lúc 0 ta ở trong tủ, mọi lúc sau đó ta ở ngoài sảnh. Theo danh sách các tập mở, chuyến đi này liên tục.](figs/03-vi.svg)

## Con đường rung

Bây giờ đến câu hỏi của Oliver, xem chiều ngược lại có đúng không. Nhà vua có một viên kỹ sư rất sợ khách đi đường buồn chán. Ông được giao làm con đường ra bức tường ở bến cảng, và ông cho đường lên một cái gò rồi xuống một cái trũng. Từ đây ta gọi mỗi cái gò là một con dốc. Càng gần tường ông càng xếp các dốc sát nhau, kẻo khách sắp đến nơi lại mất hứng. Quy tắc của ông là: ở chỗ cách tường một quãng $x$, con đường có độ cao

$$y=\sin\frac1x,\qquad 0<x\le1.$$

Phần sau nói rằng $x$ đi từ $1$ xuống dần về phía $0$ mà không bao giờ đến $0$. Sin là độ cao của một điểm trên bánh xe. Bánh xe bán kính $1$ quay tròn, và có một điểm trên vành khởi hành ở ngang tầm trục. Khi điểm ấy đã đi được một quãng $u$ dọc theo vành thì độ cao của điểm so với trục là $\sin u$. Điểm lên đến $1$, xuống đến $-1$, và sau một vòng, tức là quãng $2\pi\approx6{,}28$, mọi thứ lặp lại từ đầu. Trên con đường này, $u$ là $\frac1x$. Ở chỗ $x=1$, điểm đã đi được quãng $1$. Ở chỗ $x=0{,}1$, điểm đã đi được quãng $10$, tức là hơn một vòng rưỡi, còn ở chỗ $x=0{,}01$ là quãng $100$, gần $16$ vòng. Càng gần tường càng nhiều vòng, nhiều mãi không hết.

| | thứ nhất | thứ hai | thứ ba |
|---|---|---|---|
| đỉnh dốc, cao $1$, ở $x=$ | $0{,}637$ | $0{,}127$ | $0{,}071$ |
| đáy trũng, cao $-1$, ở $x=$ | $0{,}212$ | $0{,}091$ | $0{,}058$ |

Từ $x=1$ đến $x=0{,}01$ có $16$ đỉnh dốc, từ $x=1$ đến $x=0{,}001$ có $159$, và phía trước vẫn còn vô số. Bức tường đứng ở $x=0$, từ độ cao $-1$ lên độ cao $1$. Con đường và bức tường gộp lại là không gian của ta.

![Hình 4. Con đường rung và bức tường ở bến cảng. Trong dải hẹp sát tường, không ngòi bút nào vẽ nổi nữa.](figs/04-vi.svg)

Không gian này có liền một mảnh không? Riêng con đường thì có, vì ta đi dọc theo đường được, dốc bao nhiêu cũng mặc. Bây giờ lấy một chỗ trên tường, chẳng hạn ở độ cao $\frac12$, và một vùng nhỏ bất kỳ quanh chỗ ấy. Con đường đi qua độ cao $\frac12$ hết lần này đến lần khác, càng lúc càng sát tường, nên thế nào cũng lọt vào vùng ấy. Trong phòng bản đồ ta đã thấy: nếu trong mọi vùng quanh một chỗ đều có người của một tập liên thông thì cờ ở chỗ ấy cùng màu với cờ của tập. Vậy mỗi chỗ trên tường đều cùng màu cờ với con đường. Con đường cùng bức tường là một không gian liên thông.

![Hình 5. Một chỗ trên tường và một vùng nhỏ quanh chỗ ấy, phóng to đến mức sườn dốc trông như những vạch thẳng đứng. Con đường chạy qua vùng này vô số lần.](figs/05-vi.svg)

## Không ai đến nơi

Nhà vua muốn đích thân đi từ con đường đến bức tường. Giả sử ngài đi được. Thế thì ngài cũng đi ngược lại được, từ tường ra một chỗ trên đường, và nghĩ về chiều này dễ hơn. Hãy nhìn đồng hồ lúc quãng thời gian ở trên tường của ngài chấm dứt hẳn, và gọi lúc ấy là $s$. Đúng lúc $s$ ngài có còn ở trên tường không? Có. Ngài đã ở trên tường vào những lúc càng ngày càng sát $s$, tức là khoảng cách từ ngài đến tường hết lần này đến lần khác bằng $0$. Khoảng cách ấy thay đổi liên tục, nên đúng lúc $s$ cũng bằng $0$. Lúc $s$ ngài đứng ở một độ cao $h$ nào đó. Sau lúc $s$ thì ngài ở trên đường, ban đầu còn rất gần tường.

Đường đi thì không có cú nhảy. Vậy sau lúc $s$ có một quãng thời gian ngắn mà độ cao của ngài luôn chênh với $h$ chưa đến $1$. Nhưng trong quãng ngắn ấy ngài làm gì? Lúc $s$ ngài cách tường $0$, đến cuối quãng ngài cách tường $d$, có thể bé tí, nhưng lớn hơn $0$. Khoảng cách thay đổi liên tục, nên cũng như nước trong ấm, khoảng cách ấy nhận mọi giá trị giữa $0$ và $d$. Trong những giá trị ấy có vô số đỉnh dốc và vô số đáy trũng. Vậy nội trong quãng ngắn ấy, ngài đã có lúc ở độ cao $1$, lại có lúc ở độ cao $-1$. Nhưng không độ cao $h$ nào chênh với cả hai độ cao ấy chưa đến $1$. Nếu $h$ từ $0$ trở lên thì $h$ chênh với $-1$ ít nhất là $1$, còn nếu $h$ dưới $0$ thì $h$ chênh với $1$ nhiều hơn $1$. Không có chuyến đi nào như thế.

![Hình 6. Độ cao của nhà vua theo thời gian, ngay sau lúc s. Một đường đi thật sự thì phải ở trong dải xám ít nhất một lúc. Con đường rung thì vọt ra khỏi dải ấy ngay lập tức.](figs/06-vi.svg)

Vậy chiều ngược lại là sai. **Liên thông đường thì liên thông, nhưng liên thông chưa chắc đã liên thông đường.** Không ai chia cắt được con đường với bức tường, mà cũng không ai đi được từ bên này sang bên kia. Dốc nhiều chưa phải là cái lỗi duy nhất. Giả sử viên kỹ sư cho dốc thấp dần khi đến gần tường, với độ cao $x\cdot\sin\frac1x$. Dốc vẫn nhiều vô số, nhưng ở sát tường thì con dốc nào cũng thấp, và ta đi được đến tận bức tường, ở độ cao $0$. Làm sao qua hết vô số con dốc trong một thời gian hữu hạn? Cứ theo đồng hồ mà đi: khi đồng hồ còn phải chạy một quãng $t$ nữa thì ta đứng cách tường $t$. Dốc càng về sau càng ngắn, nên con sau tốn ít thời gian hơn con trước. Độ cao tiến về $0$, và đến cuối không có cú nhảy nào.

## Hai kiểu mảnh

Không hỏi có cắt được không mà hỏi có đi tới được không, thì các mảnh lại khác. Mọi chỗ đi được đến từ $x$ hợp thành **thành phần liên thông đường** của $x$. Nếu đi được từ $x$ đến $y$ và từ $y$ đến $z$ thì ta nối hai chuyến lại, chuyến nào cũng đi nhanh gấp đôi, và lúc đồng hồ chỉ $1$ thì có mặt ở $z$. Vì thế các thành phần liên thông đường không chờm lên nhau, và chúng cũng chia không gian thành từng mảnh.

Hàng rào ở quần đảo cũng là một ví dụ, nếu đóng thêm một tấm ván sát đất. Các thanh rào đứng trên tấm ván, còn thanh rào bị mất chỉ để lại cái đinh trên $q$. Trong mọi vùng quanh $q$ đều có đầu trên của các thanh rào, nên tất cả liền một mảnh. Nhưng ai khởi hành từ $q$ thì còn ở trong một vùng nhỏ quanh $q$ một lúc, cao hẳn trên tấm ván. Những chỗ đi qua trong lúc ấy hợp thành một tập liên thông. Ở câu chuyện trước ta đã thấy tập như thế không thể vừa chứa $q$ vừa dính một mẩu rào, vì hai bên mỗi thanh rào đều trống. Vậy tập ấy chỉ có thể gồm mỗi $q$, và không ai rời khỏi $q$ được.

![Hình 7. Hàng rào có tấm ván. Đinh q ở cùng một mảnh với các thanh rào, mà không có đường đi nào tới đinh.](figs/07-vi.svg)

| Không gian | Số thành phần liên thông | Số thành phần liên thông đường |
|---|---|---|
| đảo lưỡi liềm | $1$ | $1$ |
| năm hòn đảo khi chưa có cầu | $5$ | $5$ |
| con đường rung và bức tường | $1$ | $2$: con đường, bức tường |
| hàng rào có tấm ván và đinh $q$ | $1$ | $2$: tất cả trừ $q$, và $q$ |

Số thành phần liên thông đường có thể nhiều hơn, chứ không bao giờ ít hơn số thành phần liên thông. Thành phần liên thông đường cũng không nhất thiết đóng: con đường đến sát tường bao nhiêu cũng được, mà tường không thuộc con đường.

Biết điều này để làm gì? Muốn chỉ ra một thứ liền một mảnh thì hãy tìm đường đi, cách ấy dễ. Nhưng với một con robot phải chuyển từ tư thế này sang tư thế kia thì biết các tư thế được phép liền một mảnh vẫn chưa đủ. Robot cần chính đường đi, nên chương trình của robot tìm các thành phần liên thông đường.

## Con đường đã đi

![Hình 8. Từ con dê đến con đường rung.](figs/08-vi.svg)

::: {.verse}
**Đường ra bức tường**

| Bức tường ở sát đây rồi,
| Dốc cao dốc thấp vẫn đòi phải qua.
| Đi thêm một quãng, chẳng xa,
| Dốc còn y hệt như là lúc đi.
| Nhà vua mỏi gối, cười khì:
| Gần thì gần thật, đến thì chưa đâu.
:::

Trên đảo lưỡi liềm, bà cụ xỏ giày, gặp con dê ở giữa đường và cho dê nghỉ một ngày. Viên kỹ sư được phái đi sửa hàng rào ở bến cảng, và ông lắp thanh rào bị mất về đúng chỗ. Bây giờ hàng rào trông như một chiếc lược dựng răng lên trời, và từ chỗ nào trên lược cũng đi được đến mọi chỗ khác. Ở lưng chừng thanh rào mới lắp đã có ai đó dọn đến, một ai đó bé tí, đang ngồi viết giấy mời uống trà cho tất cả những người ở gần mình. Nếu bạn là một con bọ chét ở trên chiếc lược thì ai là người ở gần bạn?

## Bí mật toán học

> **Đường đi.** Một đường đi từ $x$ đến $y$ trong $X$ là một ánh xạ liên tục $\gamma:[0,1]\to X$ với $\gamma(0)=x$ và $\gamma(1)=y$. Không gian $X$ là liên thông đường nếu với mọi $x,y\in X$ đều có một đường đi như thế.
>
> **Định lý.** Mọi không gian liên thông đường đều liên thông. Chiều ngược lại sai. Tập
> $$\left\{\left(x;\sin\tfrac1x\right):0<x\le1\right\}\cup\left(\{0\}\times[-1,1]\right)$$
> liên thông nhưng không liên thông đường.
>
> **Thành phần liên thông đường** là các lớp của quan hệ "có đường đi từ $x$ đến $y$". Chúng lập thành một phân hoạch của $X$. Mỗi thành phần liên thông đường nằm trọn trong một thành phần liên thông, và không nhất thiết đóng.

Chữ $\gamma$ đọc là "gamma", còn $\gamma(t)$ là chỗ ta đứng lúc $t$. Tập ở giữa chính là con đường cùng với bức tường: ký hiệu $\cup$ gộp hai tập lại, còn $\{0\}\times[-1,1]$ gồm mọi cặp có số thứ nhất là $0$ và số thứ hai từ $-1$ đến $1$. Trong tiếng Anh, tập này có tên là "topologist's sine curve", tức là đường cong sin của nhà tô pô học.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đường đi | Bảng giờ của con dê | Nói cho chính xác thế nào là đi mà không nhảy |
| Liên thông đường | Từ cửa nhà nào cũng đến thăm được mọi nhà | Cách dễ nhất để chỉ ra "liền một mảnh" |
| Liên thông đường thì liên thông | Đồng hồ cầm cờ của những chỗ đã qua | Từ chuyện đi suy ra chuyện cắt |
| Chiều ngược lại sai | Dốc nhiều vô số trước bức tường | Đừng thấy "không cắt được" mà vội bảo là có đường |
| Thành phần liên thông đường | Bên này con đường, bên kia bức tường | Đếm những chỗ đi đến được |

## Thử nghĩ xem

1. Alice bỏ một điểm khỏi mặt phẳng. Phần còn lại có liên thông đường không? Nếu cô bỏ cả một đường thẳng thì sao?
2. Đỉnh dốc đầu tiên ở $x=\frac2\pi$. Ở đó $\frac1x$ bằng bao nhiêu, và điểm trên vành bánh xe đang ở đâu?
3. Có một ánh xạ liên tục từ một không gian liên thông đường lên một không gian khác, phủ hết không gian ấy. Không gian thứ hai có liên thông đường không?

::: {.answers}
**Lời giải.** 1. Có. Nếu điểm bị bỏ nằm trên đường thẳng nối hai chỗ thì đi vòng qua. Bỏ cả một đường thẳng thì mặt phẳng không còn liên thông đường, cũng không còn liên thông: hai bên là hai phần mở. 2. $\frac1x=\frac\pi2\approx1{,}57$, tức là một phần tư vòng. Điểm trên vành đang ở chỗ cao nhất, độ cao $1$. 3. Có. Lấy hai chỗ của không gian thứ hai, với mỗi chỗ chọn một chỗ của không gian thứ nhất được đưa tới đó, rồi lấy một đường đi giữa hai chỗ vừa chọn. Ánh xạ mang đường đi ấy sang, và đường đi vẫn liên tục.
:::

## Ghi chú lịch sử

**Đường cong không ai đi được.** Trên con đường của ta, ít ra vẫn dạo chơi được giữa các con dốc. Ở Warszawa có người đi xa hơn. Bronisław Knaster làm lính tải thương trong cuộc chiến năm 1920, về nhà với bệnh sốt rét, rồi năm 1921 cùng Kazimierz Kuratowski công bố một bài báo về các tập liên thông. Hai người đặt câu hỏi: có tập liên thông nào mà đến phần nhỏ nhất cũng không chứa nổi một mẩu đường đi thật sự không? Knaster dựng được một tập như thế trong luận án tiến sĩ năm 1922, bằng những phương pháp khó và thuần túy hình học. Tập ấy liền một mảnh, mà trong đó không ai đi được từ chỗ nào sang chỗ nào. Vậy một thứ không cắt được có thể không cho ta đi chuyến nào, kể cả một chuyến ngắn.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Bronisław Knaster", MacTutor History of Mathematics Archive.*
