---
title: Dãy phòng nối nhau
form: 2
quote: "Tôi trông coi một căn buồng trống. Tuần trước có kẻ lấy trộm cái ghế trong ấy. Từ đó căn buồng mới thật đâu vào đấy."
by: "Người giữ buồng nhỏ bên trái, trong báo cáo cuối năm"
---

Bốn lần Oliver gửi một con số vào gian đầu, và cả bốn lần mặt số ở gian cuối vẫn đứng ở số 0.

Hôm ấy là thứ bảy, và cậu đã đi qua cửa sau của gian kho. Sau cửa là một buồng nhỏ chẳng có gì bên trong, rồi đến ba gian lớn, rồi lại một buồng nhỏ chẳng có gì bên trong. Gian đầu có một mặt số, gian giữa có hai, gian cuối có một. Mặt số nào cũng có núm vặn, nên ai muốn đặt số bằng tay cũng được. Từ gian này sang gian kia có một đường ống, và trong mỗi ống có một cỗ máy nhận số rồi chuyển đi theo cách riêng của nó.

Oliver vặn núm ở gian đầu tới số 3, chạy vụt qua gian giữa không kịp nhìn, rồi đọc mặt số ở gian cuối. Kim chỉ số 0. Cậu chạy về, thử số 4, rồi 10, rồi 99. Sau chuyến thứ tư, cậu ngồi bệt xuống sàn gian cuối và tuyên bố cả dãy phòng đã hỏng.

![Hình 1. Ba gian lớn nằm giữa hai buồng nhỏ. Oliver đã đặt số 3 ở gian đầu, mà mặt số ở gian cuối vẫn chỉ số 0.](figs/01-vi.svg)

Số 3 dừng lại ở chỗ nào? Và một cỗ máy không đưa ra được gì thì có phải là máy hỏng không?

## Cái gửi đến và cái bị quên

Cô bé Alice không chạy. Cô đứng ở gian giữa mà nhìn. Oliver đặt số 3 thì cả hai mặt số ở đây cùng chỉ 3. Cậu đặt số 4 thì cả hai cùng chỉ 4. Vậy máy thứ nhất là máy chép: $f(x)=(x,x)$. Rồi cô tự tay vặn hai cái núm và gọi sang gian cuối để hỏi số.

| Hai số ở gian giữa | Ai đặt | Mặt số gian cuối |
|---|---|---:|
| $(3,3)$ | Oliver, từ gian đầu | 0 |
| $(4,4)$ | Oliver, từ gian đầu | 0 |
| $(5,2)$ | Alice, vặn bằng tay | 3 |
| $(3,0)$ | Alice, vặn bằng tay | 3 |
| $(0,-3)$ | Alice, vặn bằng tay | 3 |

Máy thứ hai không hỏng. Nó lấy số thứ nhất trừ đi số thứ hai: $g(x,y)=x-y$. Gặp hai số bằng nhau thì nó cho ra 0, mà máy chép lại chỉ làm ra toàn những cặp có hai số bằng nhau. Ta gọi chúng là các cặp sinh đôi.

Vậy ở gian giữa có hai tập hợp gặp nhau. Một là những gì máy thứ nhất gửi đến, tức ảnh $\operatorname{im}f$. Một là những gì máy thứ hai đưa về $0$, tức hạt nhân $\ker g$. Từ hôm thứ tư ta vẫn nói là $g$ quên các vector này. Ở đây cả hai tập hợp đều là đường thẳng gồm mọi cặp sinh đôi $(t,t)$.

Con số 0 mà Oliver đọc được mới cho biết một nửa: thứ gì được gửi đến đều bị quên. Nửa kia là ngoài những thứ ấy ra, không có gì khác bị quên. Alice lần lượt lắp hai cỗ máy dự phòng vào ống thứ hai để so sánh.

| Máy thứ hai | Nó quên gì | So với các cặp sinh đôi |
|---|---|---|
| $x-y$ | các cặp sinh đôi $(t,t)$ | bằng nhau |
| luôn cho $0$ | mọi cặp, kể cả $(5,2)$ | nhiều hơn những gì được gửi |
| $x$ | các cặp $(0,t)$ | một thứ khác hẳn: $(3,3)$ cho ra 3 |

Với cỗ máy luôn cho $0$, Oliver gửi gì thì mặt số gian cuối cũng chỉ 0. Nhưng với $(5,2)$ nó vẫn chỉ 0, trong khi đứng ở gian đầu thì không ai gửi được cặp $(5,2)$. Dãy phòng gọi là **khớp** tại gian giữa nếu hai tập hợp bằng nhau:

$$\operatorname{im}f=\ker g$$

Ngoài đời, người ta nói khớp xương, hay hai bánh răng ăn khớp. Ở đây cũng có hai thứ phải vừa khít: máy sau quên đúng những gì máy trước gửi đến, không hơn, không kém.

![Hình 2. Mặt phẳng của gian giữa, vẽ ba lần, x sang phải và y lên trên. Màu xanh là những gì máy thứ nhất gửi đến. Màu cam là những gì máy thứ hai quên. Ở hình đầu tiên hai thứ trùng nhau.](figs/02-vi.svg)

::: {.verse}
**Mặt số cuối cùng**

| Vặn ba, vặn bốn, vặn mười,
| Chạy sang gian cuối, kim lười chẳng lên.
| Hai kim gian giữa kề bên
| Chung nhau một số, máy quên tức thì.
:::

## Hai buồng nhỏ để làm gì?

Xây một căn buồng chẳng có gì bên trong để làm gì? Thật ra trong đó có một thứ. Đó là không gian $0$, gồm vector $0$ và không còn vector nào khác, mà với một vector thì cần gì đến mặt số. Một đường ống đi từ buồng nhỏ bên trái vào gian đầu, một đường ống khác đi từ gian cuối vào buồng nhỏ bên phải. Cả hai chỉ chở được số $0$. Bây giờ ở gian nào ta cũng hỏi được: cái bị quên có đúng là cái gửi đến không?

| Tại gian | Cái gửi đến | Nếu dãy khớp ở đó |
|---|---|---|
| Đầu | chỉ có $0$ | $f$ chỉ quên $0$ |
| Giữa | $\operatorname{im}f$ | $g$ quên những gì $f$ gửi đến |
| Cuối | $\operatorname{im}g$ | $g$ đạt tới cả gian cuối |

Hàng thứ nhất nói rằng không có hai số nào biến thành cùng một cặp, vì nếu có thì hiệu của chúng đã bị quên. Vậy $f$ là đơn ánh. Ở hàng cuối, đường ống dẫn vào buồng nhỏ quên hết mọi thứ trong gian cuối. Thành ra mọi thứ ấy phải do $g$ gửi đến, và $g$ là toàn ánh. Hai cỗ máy của chúng ta qua được cả ba phép thử: máy chép chỉ đưa số $0$ về $(0,0)$, và số $t$ nào ở gian cuối cũng đến được từ $(t,0)$.

Ba không gian đứng giữa hai không gian $0$ như thế, nếu khớp tại cả ba chỗ, thì gọi là một **dãy khớp ngắn**. Người ta viết nó trên một dòng:

$$0\to U\xrightarrow{\;f\;}V\xrightarrow{\;g\;}W\to0$$

## Hai, năm, ba

Bà Gessolk kể rằng tầng dưới có một dãy phòng nữa, lúc xây xong đã thử và thấy khớp. Gian đầu có hai mặt số, gian cuối có ba. Gian giữa thì nhiều năm nay không ai vào, vì cửa bị kẹt. Mặt số nào ở đó cũng đặt riêng được, nên có bao nhiêu mặt số thì số chiều là bấy nhiêu. Sau cánh cửa ấy có mấy mặt số?

Hai gian hai bên biết câu trả lời. Máy thứ nhất là đơn ánh, nên nó gửi vào gian giữa một không gian 2 chiều. Máy thứ hai quên đúng chừng ấy, và nó lấp đầy gian cuối, nơi có 3 chiều. Phần bị quên cộng với phần đạt tới thì bằng tất cả, như ta đã thấy hôm thứ tư. Vậy có $2+3=5$ mặt số. Bà Gessolk ghé vai đẩy cửa, và đúng là có năm, trước mặt số thứ tư còn nửa cái bánh mì kẹp.

![Hình 3. Ba số chiều vẽ thành ba thanh. Thanh ở giữa ghép từ phần đến từ bên trái và phần đi tiếp sang bên phải.](figs/03-vi.svg)

Đằng sau phép đếm ấy còn một điều mạnh hơn. Định lý hôm thứ tư nói $V/\ker g\cong\operatorname{im}g$. Ở đây $\ker g$ là $f(U)$, một bản sao của $U$, còn $\operatorname{im}g$ là cả $W$. Vậy gian cuối là một bản sao của không gian thương, $W\cong V/f(U)$. Chiều ngược lại cũng được. Với $U$ là một không gian con bất kỳ của $V$,

$$0\to U\to V\to V/U\to0$$

là một dãy khớp ngắn. Ánh xạ đầu để yên mọi vector, ánh xạ sau là ánh xạ thương của hôm thứ ba.

Ở trường bạn đã gặp một dãy như vậy. Đạo hàm của $a+bx+cx^2$ là $b+2cx$. Nó quên các hằng số $a$, ngoài ra không quên gì, và mọi $b+cx$ đều là đạo hàm, cụ thể là của $bx+\tfrac12cx^2$. Vậy các hằng số, các đa thức bậc không quá 2 và các đa thức bậc không quá 1 đứng thành một dãy khớp ngắn, với số chiều là 1, 3 và 2.

Còn ở đáy Xưởng Tối là Số Tám, một cỗ máy có tám mặt số. Mỗi nhịp của nó là một lần dùng một ánh xạ tuyến tính $A$ trên một không gian $V$ tám chiều. Hình 4 vẽ một nhịp của nó. Ở các mặt từ 5 đến 8, biết số mới thì tìm lại được số cũ. Thế là một nhịp chỉ quên những cách đặt mà ngoài mặt 1 và mặt 4, mặt nào cũng chỉ $0$. Chúng làm thành một không gian $K$ hai chiều, và ta có dãy

$$0\to K\to V\xrightarrow{\;A\;}\operatorname{im}A\to0.$$

Dựng như vậy thì dãy này khớp. Vậy sau một nhịp, các giá trị hiện trên mặt số làm thành không gian $\operatorname{im}A$ có $8-2=6$ chiều.

![Hình 4. Một nhịp của Số Tám. Số ở mặt 3 sang mặt 2, số ở mặt 2 sang mặt 1. Số ở mặt 1 và mặt 4 thì mất. Hai mũi tên ngược chiều nối hai mặt số chạy thành một đôi, và đôi ấy không mất gì.](figs/04-vi.svg)

## Dãy dài hơn

Cũng tầng ấy còn có một dãy bốn gian, số chiều lần lượt là 1, 3, 4, 2, nằm giữa hai buồng nhỏ và khớp tại mọi chỗ. Ở mỗi gian, số chiều bằng phần được gửi đến cộng với phần đi tiếp.

| Gian | Số chiều | Từ bên trái đến | Đi tiếp sang phải |
|---|---:|---:|---:|
| Thứ nhất | 1 | 0 | 1 |
| Thứ hai | 3 | 1 | 2 |
| Thứ ba | 4 | 2 | 2 |
| Thứ tư | 2 | 2 | 0 |

Phần đi tiếp từ gian này chính là phần đến được gian sau, nên nó được đếm hai lần, ở hai gian liền nhau. Nếu cộng các số chiều, đan dấu cộng trừ, thì mỗi phần ấy một lần mang dấu cộng, một lần mang dấu trừ, và cuối cùng chẳng còn gì: $1-3+4-2=0$. Lý do này đúng cho mọi dãy khớp gồm hữu hạn không gian có số chiều hữu hạn, đặt giữa hai không gian $0$.

![Hình 5. Bốn số chiều vẽ thành bốn thanh. Phần cùng một màu đi từ thanh này sang thanh kế tiếp. Vì thế thanh thứ nhất và thanh thứ ba cộng lại cao bằng thanh thứ hai và thanh thứ tư cộng lại.](figs/05-vi.svg)

## Đường về là một lựa chọn

Mặt số cuối của dãy gian đầu tiên chỉ số 3. Trước đó ở gian giữa là gì? Có thể là $(5,2)$, là $(3,0)$, là $(0,-3)$, hay bất cứ cặp nào khác trong lớp kề ấy. Nhưng ta có thể hẹn nhau một đường về. Oliver đề nghị $s(t)=(t,0)$, còn Alice đề nghị $r(t)=(0,-t)$. Cả hai đều tuyến tính, và sau đó dùng $g$ thì lại được $t$. Một ánh xạ tuyến tính như vậy gọi là một **lát cắt** của $g$.

Có đường về rồi thì cặp nào cũng tách ra được. Oliver xét $(5,2)$. Mặt số cuối chỉ 3, đường về của cậu dẫn tới $(3,0)$, và từ đó đến $(5,2)$ còn thiếu $(2,2)$, một cặp sinh đôi. Alice thì về tới $(0,-3)$ và còn thiếu $(5,5)$, cũng là một cặp sinh đôi:

$$\begin{gathered}(5,2)=(2,2)+(3,0)\\(5,2)=(5,5)+(0,-3)\end{gathered}$$

![Hình 6. Cùng một cặp số, tách ra theo hai cách. Đường xanh là đường của các cặp sinh đôi. Hai đường cam là hai đường về.](figs/06-vi.svg)

Cách ấy dùng được cho mọi $v$ ở giữa một dãy khớp ngắn bất kỳ, hễ có đường về $s$. Ánh xạ $g$ đưa hiệu $v-s(g(v))$ tới $g(v)-g(v)=0$. Vậy hiệu ấy bị quên, và vì dãy khớp nên nó đến từ $U$.

Với một cặp sinh đôi khác và một cặp khác trên đường về của mình, Oliver có tách $(5,2)$ theo cách thứ hai được không? Các cặp $(t,0)$ của cậu có số thứ hai bằng $0$. Vậy cả số 2 phải do cặp sinh đôi mang tới, và cặp ấy chỉ có thể là $(2,2)$. Chỉ có một cách.

Với hai không gian con $A$ và $B$ của $V$ cũng thế, nếu chúng chỉ có chung vector $0$. Giả sử $a+b=a'+b'$. Khi đó $a-a'=b'-b$. Vector này thuộc cả $A$ lẫn $B$, nên nó là $0$, và $a=a'$, $b=b'$. Nếu thêm nữa, vector nào của $V$ cũng là một tổng như vậy, thì $V$ gọi là **tổng trực tiếp** của $A$ và $B$, viết là $V=A\oplus B$. Mỗi cái là một không gian con bù của cái kia, như ta đã gọi hôm thứ tư.

Có lát cắt $s$ thì $V=f(U)\oplus s(W)$. Ta vừa thấy mọi $v$ đều là một tổng. Còn nếu $s(w)$ cũng thuộc $f(U)$ thì $g$ quên nó, nên $0=g(s(w))=w$ và $s(w)=0$. Người ta nói dãy khớp ấy **chẻ ra**.

Có phải dãy khớp ngắn nào của các không gian vector cũng có đường về? Có. Ta lấy một cơ sở của $W$, rồi với mỗi vector của cơ sở, chọn một vector mà $g$ đưa tới nó. Trên một cơ sở, ta được tùy ý quy định ánh xạ tuyến tính, phần còn lại tự theo. Khi số chiều vô hạn, ta tạm tin rằng $W$ có cơ sở, như ở Chương 1. Nhưng lát cắt ấy không có sẵn, phải có người chọn. Ở trường, sự lựa chọn ấy là hằng số tích phân. Ai đi ngược từ đạo hàm $2x$ về thì có thể lấy hàm bằng $0$ tại $0$, tức $x^2$, hoặc hàm bằng $0$ tại $1$, tức $x^2-1$. Không gian thương thì không cần ai chọn gì.

## Chiếc đồng hồ không có đường về

Oliver nghĩ rằng hễ cộng được thì có đường về. Alice lấy ra ba mặt đồng hồ, trên đó ta chỉ cộng giờ chứ không làm gì khác: một mặt có hai giờ, một mặt có bốn giờ, rồi lại một mặt có hai giờ. Máy thứ nhất nhân đôi số giờ. Máy thứ hai hỏi giờ ấy chẵn hay lẻ, rồi chỉ 0 hoặc 1. Những giờ được gửi đến đồng hồ lớn là 0 và 2. Những giờ bị quên ở đó cũng là 0 và 2. Dãy này khớp tại mọi chỗ.

Bây giờ có người muốn một đường về giữ được phép cộng. Nó phải đưa 1 tới một giờ lẻ, là 1 hoặc 3. Trên đồng hồ nhỏ $1+1=0$. Trên đồng hồ lớn $1+1=2$, còn $3+3=6$, tức lại là 2. Thứ đáng lẽ phải về 0 thì lại về 2, nên không có đường về nào.

![Hình 7. Ba mặt đồng hồ. Các giờ màu xanh được gửi đến từ bên trái và bị quên khi sang bên phải. Không có giờ lẻ nào nhân đôi lên mà được 0.](figs/07-vi.svg)

Chẳng phải ta đã chứng minh là lúc nào cũng có đường về sao? Ta chứng minh điều ấy cho không gian vector, mà các giờ trên đồng hồ lớn không làm thành không gian vector trên trường nào cả. Cứ giả sử chúng làm thành một không gian vector. Gọi $v$ là giờ 2. Nó khác $0$, mà $v+v=0$, tức là $(1+1)v=0$. Nếu số $1+1$ của trường khác $0$, ta chia được cho nó và có $v=0$. Vậy trong trường ấy $1+1=0$, và khi đó giờ nào cộng với chính nó cũng phải được $0$. Nhưng trên đồng hồ, giờ 1 cho $1+1=2$, mà giờ 2 không phải là giờ 0. Thế nên các giờ này không có cơ sở, và cách chứng minh của ta không dùng được. Những thứ chỉ cộng và trừ được như thế gọi là nhóm abel, và với chúng thì mỗi lần gặp một dãy khớp lại phải hỏi xem nó có chẻ ra không.

## Con đường đã đi

![Hình 8. Từ một mặt số chỉ 0 đến việc chọn một đường về.](figs/08-vi.svg)

Tối đến, bà Gessolk khóa van hơi. Chủ nhật là ngày lau lò, và suốt một ngày ấy trong gian lò nhìn rõ được mọi thứ, muốn thử gì cũng được: ngọn đèn, tấm mành, sàn nhà với chiếc đinh đồng. Bà để một tờ giấy kẻ ô lên ghế đẩu rồi đưa cho Oliver một viên phấn.

Hai người đứng ở hai chỗ trên cùng một vệt sáng và làm theo cùng một quy tắc. Với những quy tắc nào, họ luôn dừng trên cùng một vệt?

## Bí mật toán học

> **Định nghĩa.** Một dãy ánh xạ tuyến tính là khớp tại không gian $V$ nếu ảnh của ánh xạ đi vào $V$ bằng hạt nhân của ánh xạ đi ra khỏi $V$. Dãy khớp ngắn là dãy $0\to U\to V\to W\to0$, với các ánh xạ $f:U\to V$ và $g:V\to W$, khớp tại $U$, $V$ và $W$.
>
> **Ý nghĩa.** $f$ là đơn ánh, $\operatorname{im}f=\ker g$, và $g$ là toàn ánh. Khi đó $W\cong V/f(U)$. Nếu $V$ có số chiều hữu hạn thì $\dim V=\dim U+\dim W$.
>
> **Đường về.** Với mỗi dãy khớp ngắn của các không gian vector có một ánh xạ tuyến tính $s:W\to V$ sao cho $g(s(w))=w$ với mọi $w$, gọi là một lát cắt của $g$. Với mỗi lát cắt, $V=f(U)\oplus s(W)$.
>
> **Dãy dài hơn.** Nếu $0\to V_1\to V_2\to\dots\to V_n\to0$ khớp tại mọi chỗ và mọi số chiều đều hữu hạn, thì $\dim V_1-\dim V_2+\dim V_3-\dots=0$.

Mọi không gian ở đây đều là không gian vector trên cùng một trường $F$. Số $0$ ở hai đầu là không gian chỉ có vector $0$. Dấu $\oplus$ chỉ tổng trực tiếp: mỗi $v$ của $V$ viết được theo đúng một cách thành một vector của $f(U)$ cộng một vector của $s(W)$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Khớp | Cặp sinh đôi được gửi đến, cặp sinh đôi bị quên | Biết ánh xạ sau quên gì |
| $0$ bên trái, $0$ bên phải | Hai buồng nhỏ | Viết gọn "đơn ánh" và "toàn ánh" |
| $0\to U\to V\to V/U\to0$ | Không gian con và không gian thương trên một dòng | Nhận ra một không gian thương |
| $5=2+3$ | Cánh cửa bị kẹt | Đếm mà không cần nhìn vào trong |
| $1-3+4-2=0$ | Những phần đi từ thanh này sang thanh kia | Tìm một số chiều còn thiếu |
| Lát cắt | Hai đường về từ số 3 | Đi ngược lại $g$ theo một lựa chọn |
| Tổng trực tiếp | $(5,2)=(2,2)+(3,0)$ | Tách mỗi vector theo đúng một cách |
| Dãy không chẻ ra | Đồng hồ bốn giờ | Thấy cơ sở có ích ở chỗ nào |

## Thử nghĩ xem

1. Trong ống thứ nhất giờ là máy $f(x)=(x,2x)$. Máy thứ hai nào làm cho dãy phòng khớp, $2x-y$ hay $x-y$?
2. Một dãy nằm giữa hai buồng nhỏ, khớp tại mọi chỗ, các gian có số chiều $2$, $5$, $n$ và $1$. Tìm $n$.
3. Bà Gessolk muốn một đường về cho $g(x,y)=x-y$ dẫn từ 3 tới $(5,2)$. Đó là đường nào? Nó tách $(5,2)$ ra sao?

::: {.answers}
**Lời giải.** 1. Là máy $2x-y$. Nó quên các cặp có $y=2x$, và đó đúng là các cặp $(x,2x)$ được gửi đến. Nó cũng đạt tới mọi số $t$, chẳng hạn từ $(0,-t)$. Máy $x-y$ đưa $(1,2)$ tới $-1$, nên nó không quên những gì được gửi đến. 2. $2-5+n-1=0$, nên $n=4$. Thử lại: từ gian thứ nhất đi tiếp 2, từ gian thứ hai $5-2=3$, từ gian thứ ba $4-3=1$, từ gian thứ tư $1-1=0$. 3. Đường về phải tuyến tính, nên nó đưa 1 tới một phần ba của $(5,2)$: $r(t)=(\tfrac53t,\tfrac23t)$. Thử lại: $\tfrac53t-\tfrac23t=t$. Cặp $(5,2)$ nằm ngay trên đường về này, nên nó là $(0,0)+(5,2)$.
:::

## Ghi chú lịch sử

**Người đãng trí tìm ra dãy khớp.** Witold Hurewicz sinh năm 1904 ở Łódź, học ở Vienna, về sau làm trợ lý ở Amsterdam. Người ta nhớ đến ông nhiều nhất vì hai khám phá. Một là các nhóm đồng luân bậc cao, một công cụ để nghiên cứu hình dạng, vào các năm 1935 và 1936. Hai là các dãy khớp, năm 1941. Công trình của ông mở đường cho ngành đại số đồng điều. Một cuốn từ điển tiểu sử các nhà khoa học tả ông là người uyên bác, duyên dáng và đãng trí đến mức mẫu mực. Cũng theo cuốn ấy, có lẽ chính tật này đã khiến ông mất mạng. Năm 1956, trong một chuyến đi chơi của hội nghị ở Mexico, ông ngã từ một kim tự tháp cổ và mất hai ngày sau đó ở Mérida.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Witold Hurewicz", MacTutor History of Mathematics Archive.*
