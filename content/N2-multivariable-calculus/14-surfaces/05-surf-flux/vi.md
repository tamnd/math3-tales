---
title: Bên nào là bên ngoài?
form: 2
quote: "Nhãn ghi là NGOÀI, thế là tôi đi ra ngoài. Giờ tôi đang ở trong tủ quần áo."
by: "Một vị khách dự tiệc"
---

Thứ sáu có ba trăm cái nhãn được đưa tới, cái nào cũng ghi chữ NGOÀI.

Bà Nell đặt nhãn là vì chuyện tối hôm trước. Alice ngồi cầm nến trong chiếc lều tròn lớn, Oliver đứng phía trước lều cũng với một ngọn nến, và cả hai ghi lại có bao nhiêu gió lọt qua vải ở phía tây. Alice ghi $+36$ mét khối mỗi giây, vì chừng ấy gió tới chỗ cô. Oliver ghi $-36$, vì chừng ấy gió bỏ cậu mà đi. Hai bạn đo cùng một cơn gió qua cùng một tấm vải, vậy mà nhìn hai tờ giấy thì chẳng biết nghe ai. Cả hai đều quên ghi mình đếm theo chiều nào.

![Hình 1. Cùng cơn gió ấy, cùng tấm vải ấy. Bên trong là được thêm, bên ngoài là mất đi.](figs/01-vi.svg)

Vậy nên từ giờ mỗi mảnh vải đều có một cái nhãn ở một trong hai phía, và cây sào đứng ở phía có nhãn. Cái gì đi qua theo chiều cây sào thì tính dấu cộng, đi ngược cây sào thì tính dấu trừ. Với lều, cũng như với mọi lớp vỏ có bên trong, người ta dán nhãn ở phía ngoài. Khi ấy dấu trừ của Oliver là đúng, và Alice cũng đúng, chỉ cần cô ghi thêm: đếm theo chiều vào trong.

## Tấm lưới trong gió

Làm sao tính ra một con số như thế? Hãy bắt đầu với một thứ phẳng. Bà Nell giơ một tấm lưới rộng một mét vuông ra trước cơn gió thổi thẳng về đông, $2$ mét mỗi giây. Ở mỗi chỗ, gió có một mũi tên, nên đây là một trường vector như ở Chương 12, và ở đây mũi tên chỗ nào cũng là $(2;0;0)$.

Nếu lưới vuông góc với gió thì trong một giây có một khối khí dài $2$ mét đi qua, tức $2$ mét khối. Xoay lưới đi thì gió qua ít hơn, còn nếu để lưới nằm dọc theo gió thì chẳng có gì qua cả. Lượng khí đi qua trong một giây lấp đầy một chiếc hộp xiên. Đáy hộp là tấm lưới, các cạnh dài là mũi tên của gió. Thể tích hộp xiên bằng đáy nhân chiều cao, mà chiều cao thì đo dọc theo cây sào của lưới, không đo dọc theo gió.

![Hình 2. Khối khí đi qua lưới trong một giây, nhìn từ bên. Hai hộp dài như nhau, nhưng hộp xiên thấp hơn khi đo thẳng từ tấm lưới.](figs/02-vi.svg)

Gọi $\mathbf n$ là cây sào dài $1$ của lưới và $\mathbf F$ là mũi tên của gió. Chiều cao này chính là tích vô hướng $\mathbf F\cdot\mathbf n$, tức phần gió đi dọc theo cây sào (Chương 1). Bà Nell thử sáu tư thế, với những cây sào mà độ dài kiểm tra được bằng tay, vì $0{,}8^2+0{,}6^2=1$:

| Cây sào $\mathbf n$ của lưới | $\mathbf F\cdot\mathbf n$ | Qua một mét vuông, m³ mỗi giây |
|---|---|---:|
| $(1;0;0)$, xuôi gió | $2\cdot1$ | $2$ |
| $(0{,}8;0;0{,}6)$ | $2\cdot0{,}8$ | $1{,}6$ |
| $(0{,}6;0;0{,}8)$ | $2\cdot0{,}6$ | $1{,}2$ |
| $(0;0;1)$, dựng đứng | $2\cdot0$ | $0$ |
| $(-0{,}6;0;0{,}8)$ | $2\cdot(-0{,}6)$ | $-1{,}2$ |
| $(-1;0;0)$, ngược gió | $2\cdot(-1)$ | $-2$ |

Dòng đầu và dòng cuối là cùng một tấm lưới. Chỉ có cái nhãn nằm ở phía bên kia, nên chỉ có dấu là khác.

Lượng đi qua được gọi là **thông lượng**. "Thông" là đi suốt qua, và người ta dùng chữ này cả khi chẳng có gì chảy, chẳng hạn với ánh sáng hay lực của nam châm.

## Mưa trên lều

Lều thì không phẳng. Vậy ta lại làm điều đã làm suốt cả tuần: cắt thành những tấm ván nhỏ, với mỗi tấm lấy $\mathbf F\cdot\mathbf n$ nhân diện tích, rồi cộng lại. Viết thành công thức thì đây là tích phân mặt của $\mathbf F\cdot\mathbf n$, và người ta gọi là tích phân mặt loại hai, ký hiệu

$$\iint_S\mathbf F\cdot d\mathbf S=\iint_S\mathbf F\cdot\mathbf n\,dS.$$

Khi tính thì gặp một điều dễ chịu. Cây sào dài $\mathbf N=\mathbf r_u\times\mathbf r_v$ cùng hướng với $\mathbf n$, mà độ dài của sào lại đúng bằng hệ số đổi đất thành vải. Vậy $\mathbf n\,dS$ chính là $\mathbf N\,du\,dv$, chẳng cần khai căn gì. Cây sào thế nào thì cứ để nguyên thế mà dùng.

Mọi người thử với mưa. Cho mưa rơi thẳng xuống, mỗi phút một lít trên mỗi mét vuông đất, vậy $\mathbf F=(0;0;-1)$. Mũi tên này không cho biết hạt mưa rơi nhanh hay chậm. Mũi tên chỉ hướng mưa đi, và độ dài cho biết mỗi phút có bao nhiêu lít đi qua một mét vuông đặt vuông góc với mưa. Trên chiếc lều tròn, cây sào là $(u;v;1)$, nên ở đâu cũng có $\mathbf F\cdot\mathbf N=-1$. Tổng vì thế bằng trừ diện tích mặt đất, $-9\pi\approx-28{,}27$ lít mỗi phút. Dấu trừ cho biết mưa đi ngược chiều cây sào, từ ngoài vào trong. Lều có tới $64{,}1$ mét vuông vải mà hứng mưa chẳng nhiều hơn hình tròn phẳng bên dưới. Ba vòng hôm thứ tư cho thấy vì sao. Ở đây ta chỉ đếm số lít, không ghi dấu trừ:

| Vòng | Vải, m² | Mưa trên 1 m² vải | Mưa trên cả vòng |
|---|---:|---:|---:|
| $0$ tới $1$ | $3{,}51$ | $0{,}89$ | $3{,}14$ |
| $1$ tới $2$ | $16{,}99$ | $0{,}55$ | $9{,}42$ |
| $2$ tới $3$ | $42{,}29$ | $0{,}37$ | $15{,}71$ |

Cột thứ ba là $1$ chia cho độ dài cây sào. Vải càng dốc thì càng nhiều vải, và mỗi mét vuông càng hứng ít mưa. Hai điều này bù nhau vừa khít, và còn lại đúng cái bóng của lều khi mặt trời ở ngay trên đỉnh.

![Hình 3. Mưa trên lều, cắt qua giữa. Giữa hai vạch xám, ở đâu cũng có lượng mưa như nhau. Gần đỉnh, mưa gặp 0,52 mét vải, gần mép gặp 1,46 mét.](figs/03-vi.svg)

Cơn gió tối hôm trước cũng vậy. Gió thổi về đông, $2$ mét mỗi giây. Với gió, cái bóng là hình chiếc lều nhìn từ phía tây, một hình dưới vòm rộng $6$ mét, cao $4{,}5$ mét, diện tích $\frac23\cdot6\cdot4{,}5=18$ mét vuông. Hệ số $\frac23$ có từ tích phân của $4{,}5-\frac12y^2$. Vậy $2\cdot18=36$ mét khối đi vào qua nửa phía tây, và nếu vải không cản gió thì $36$ đi ra qua nửa phía đông. Qua mặt đất thì không có gì, vì gió thổi dọc theo đất. Khi mọi nhãn đều ở phía ngoài, tổng là $-36+36=0$: lượng khí trong lều không tăng cũng không giảm.

::: {.verse}
**Hai ngọn nến**

| Gió vào rồi gió lại ra,
| Hai cây nến cãi nhau qua vách lều.
| Một bên bảo: "Gió thêm nhiều!"
| Bên kia lại bảo: "Mất tiêu cả rồi!"
| Cãi nhau tới sáng chẳng thôi,
| Chỉ vì chưa nói đếm xuôi chiều nào.
:::

## Chiếc hộp và quả bóng

Với cơn gió tối hôm trước, thông lượng qua cả chiếc lều kín là $0$. Với mưa thì không, nhưng lúc ấy ta chưa tính mặt đất, mà lều không có sàn thì chưa phải là lớp vỏ kín. Vậy thông lượng qua một lớp vỏ kín có phải lúc nào cũng bằng $0$? Bà Nell lấy một chiếc hộp cạnh một mét, một góc ở $(0;0;0)$, góc đối diện ở $(1;1;1)$, và nghĩ tới một cơn gió càng xa góc ấy càng mạnh: ở chỗ $(x;y;z)$ gió là $(x;y;z)$. Cả sáu nhãn đều dán bên ngoài.

| Mặt hộp | Cây sào hướng ra ngoài | $\mathbf F\cdot\mathbf n$ trên mặt này | Thông lượng |
|---|---|---:|---:|
| $x=1$ | $(1;0;0)$ | $x=1$ | $1$ |
| $x=0$ | $(-1;0;0)$ | $-x=0$ | $0$ |
| $y=1$ và $y=0$ | $(0;1;0)$ và $(0;-1;0)$ | $1$ và $0$ | $1$ và $0$ |
| $z=1$ và $z=0$ | $(0;0;1)$ và $(0;0;-1)$ | $1$ và $0$ | $1$ và $0$ |

![Hình 4. Chiếc hộp được tách ra một chút. Mỗi mặt màu cam cho thoát ra 1. Ba mặt màu xanh dương gặp nhau ở góc (0; 0; 0), được chấm một chấm trên mỗi mặt, và không có gì đi qua ba mặt ấy.](figs/04-vi.svg)

Cộng lại là $3$. Vậy mỗi giây gió đi ra nhiều hơn đi vào ba mét khối, và ở đâu đó trong hộp phải có thêm khí mới. Với quả bóng bán kính $a$ quanh $(0;0;0)$ thì tính còn nhanh hơn. Ở đó gió thổi thẳng ra ngoài, dọc theo cây sào, và ở đâu trên vỏ cũng dài $a$. Vậy thông lượng bằng $a$ nhân diện tích, $a\cdot4\pi a^2=4\pi a^3$. Số này gấp ba thể tích quả bóng, $\frac43\pi a^3$, mà với chiếc hộp ta cũng được gấp ba thể tích. Alice ghi bên cạnh một dấu hỏi. Câu trả lời là một định lý lớn, nằm ở Chương 15.

## Dải khăn

Buổi tối, bà Nell may cho giáo sư Abel một dải khăn đeo chéo vai, vì ông sẽ khai tiệc. Bà lấy một dải vải dài, vòng lại thành đường tròn rồi khâu hai đầu vào nhau. Lúc ấy đã khuya, và dải vải đã lật đi nửa vòng mà bà không để ý. Rồi Oliver phải gắn nhãn, cứ cách một gang tay một cái, cái nào cũng ở cùng phía với cái trước.

Cậu đi hết vòng, và cái nhãn cuối cùng nằm ngay sau lưng cái đầu tiên, ở phía bên kia của chính mảnh vải ấy.

![Hình 5. Bên trái là dải khăn không xoắn: mọi nhãn ở cùng một phía. Bên phải là dải khăn của bà Nell. Đi theo các cây sào từ cây màu xanh dương ở u = 0 hết một vòng, ta gặp cây cuối cùng màu cam, ở u = 2π, tại đúng chỗ cũ nhưng về phía bên kia. Các sào vẽ nét đứt nằm khuất sau vải.](figs/05-vi.svg)

Cậu không làm sai chỗ nào. Muốn kiểm tra bằng số thì ta viết dải khăn ra. Cho đường giữa là đường tròn bán kính $2$ và dải khăn rộng một đơn vị. Khi đi được một góc $u$ trên đường tròn thì khăn lật đi một góc $u/2$. Vậy ở cách đường giữa một khoảng $v$, với $v$ từ $-\frac12$ tới $\frac12$, ta có chỗ

$$\mathbf r(u;v)=\Bigl(\bigl(2+v\cos\tfrac u2\bigr)\cos u;\ \bigl(2+v\cos\tfrac u2\bigr)\sin u;\ v\sin\tfrac u2\Bigr).$$

Trên đường giữa, nơi $v=0$, hai mũi tên ở điểm đầu $u=0$ là $\mathbf r_u=(0;2;0)$ và $\mathbf r_v=(1;0;0)$. Nhân có hướng hai mũi tên này được $(0;0;-2)$, nên cây sào dài $1$ là $(0;0;-1)$. Các dòng khác cũng tính như vậy:

| Góc $u$ trên đường đi | Cây sào |
|---|---|
| $0$ | $(0;0;-1)$, chúc thẳng xuống |
| một phần tư vòng, $\pi/2$ | khoảng $(0;0{,}71;-0{,}71)$ |
| nửa vòng, $\pi$ | $(-1;0;0)$, nằm ngang |
| ba phần tư vòng, $3\pi/2$ | khoảng $(0;-0{,}71;0{,}71)$ |
| hết một vòng, $2\pi$ | $(0;0;1)$, dựng thẳng lên |

Từ dòng này sang dòng kia, cây sào chỉ nghiêng thêm một chút, không nhảy chỗ nào. Vậy mà dòng đầu và dòng cuối lại là cùng một chỗ. Hay là gắn nhãn theo cách khác? Ở mỗi chỗ chỉ có hai phía, và nhãn bên cạnh phải ở cùng phía với nhãn này. Vậy cái nhãn đầu tiên quyết định mọi cái còn lại, và cả hai cách chọn cái đầu tiên đều dẫn tới cùng một rắc rối.

Cách chọn một phía mà không có bước nhảy, ở mỗi chỗ một cây sào dài $1$, được gọi là một **định hướng**. Lều, quả bóng, chiếc lốp đều có định hướng, mà có tới hai, vì có thể lật mọi cái nhãn sang phía kia cùng một lúc. Với chiếc hộp thì phải nói thêm một chút, vì ở các cạnh, cây sào nhảy thật, từ mặt này sang mặt kế bên. Khi ấy mỗi mặt được chọn phía riêng, và các lựa chọn phải khớp nhau: mọi nhãn đều ở ngoài, hoặc mọi nhãn đều ở trong. Dải khăn xoắn thì không có định hướng nào. Các nhà toán học gọi dải ấy là **dải Möbius**. Trên một mảnh nhỏ của dải, ta còn phân biệt được hai phía, nhưng trên cả dải thì không, nên hỏi thông lượng qua cả dải là hỏi vô nghĩa.

## Con đường đã đi

![Hình 6. Từ ba trăm cái nhãn tới dải khăn mà nhãn cũng đành chịu.](figs/06-vi.svg)

Giáo sư Abel đeo dải khăn vào và thích lắm. Ông bảo ông đã nhiều lần mặc áo trái, nhưng chưa từng có thứ gì không thể mặc trái được.

Đêm khuya, một người thợ may khác tới, tay cắp cuốn sổ của riêng mình. Ông cũng đã đo đúng chiếc lều tròn ấy, nhưng đặt lên đó những sợi chỉ khác hẳn. Hầu như chẳng cây sào nào của ông dài bằng sào của chúng ta. Vậy $64{,}1$ mét vuông vải và những lít mưa của chúng ta có còn đáng tin không?

## Bí mật toán học

> **Định hướng.** Một định hướng của mặt cho ở mỗi chỗ một vector pháp tuyến đơn vị $\mathbf n$, thay đổi không có bước nhảy. Nếu $\mathbf n$ là định hướng thì $-\mathbf n$ cũng vậy. Với lớp vỏ kín, ta chọn $\mathbf n$ hướng ra ngoài. Nếu lớp vỏ kín có cạnh, như chiếc hộp, thì mỗi mảnh trơn có $\mathbf n$ riêng, và mọi $\mathbf n$ đều hướng ra ngoài.
>
> **Thông lượng.** Nếu $\mathbf F$ là một trường vector liên tục và $\mathbf r$ trên $D$ là một mặt chính quy có các cây sào $\mathbf r_u\times\mathbf r_v$ đứng ở phía đã chọn, thì
>
> $$\iint_S\mathbf F\cdot d\mathbf S=\iint_S\mathbf F\cdot\mathbf n\,dS=\iint_D\mathbf F(\mathbf r)\cdot(\mathbf r_u\times\mathbf r_v)\,du\,dv.$$
>
> Với $-\mathbf n$ thì thông lượng đổi dấu. Mặt gồm nhiều mảnh có các phía khớp nhau: cộng lại.
>
> **Đồ thị** $z=f(x;y)$, sào hướng lên, $\mathbf F=(P;Q;R)$: $\ \iint_D(-Pf_x-Qf_y+R)\,dx\,dy$.
>
> **Dải Möbius.** Dải không có định hướng, nên không định nghĩa được thông lượng qua cả dải.

Vector pháp tuyến đơn vị là cây sào dài $1$. Mũi tên $d\mathbf S$ là mảnh vải nhỏ kèm theo cây sào đứng trên đó. $P$, $Q$, $R$ là ba số của trường tại chỗ đang xét trên mặt. Một lớp vỏ trơn và kín trong không gian luôn có bên trong và bên ngoài; điều này đúng, nhưng chứng minh khó, nên ta tạm tin.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cái nhãn | Chữ NGOÀI ở một phía của vải | Chốt dấu trước khi đếm |
| $\mathbf F\cdot\mathbf n$ | Hộp khí xiên trên tấm lưới | Lượng đi qua một mét vuông |
| Thông lượng | Mưa trên lều bằng mưa trên bóng của lều | Gió, nước, ánh sáng qua một lớp vỏ |
| Lớp vỏ kín | Chiếc hộp cho thoát ra 3 | Ra nhiều hơn vào |
| Dải Möbius | Nhãn cuối nằm sau nhãn đầu | Một mặt chỉ có một phía |

## Thử nghĩ xem

1. Một mái nhà có độ cao $f(x;y)=x$ trên hình vuông $0\le x\le1$, $0\le y\le1$, nhãn dán ở phía trên. Gió $(1;0;0)$ thổi tới. Hãy tính thông lượng và giải thích dấu.
2. Chiếc lều tròn được lót thêm một tấm vải phẳng làm sàn, nên thành lớp vỏ kín. Mọi nhãn ở phía ngoài. Thông lượng của mưa $(0;0;-1)$ qua cả lớp vỏ là bao nhiêu?
3. Có người cắt ngang dải khăn xoắn của bà Nell ở một chỗ và không khâu lại. Giờ dải ấy có định hướng không?

::: {.answers}
**Lời giải.** 1. Cây sào là $(-f_x;-f_y;1)=(-1;0;1)$, nhân với gió thì ở đâu cũng được $-1$. Đất có diện tích $1$, nên thông lượng là $-1$. Mái cao dần về đông, nên gió từ phía tây gặp phía trên của mái và đi từ phía có nhãn sang phía không nhãn. Vì vậy có dấu trừ. 2. Qua lều là $-9\pi$. Ở sàn, nhãn nằm phía dưới, cây sào là $(0;0;-1)$ và $\mathbf F\cdot\mathbf n=1$, nên được $+9\pi$. Cộng lại là $0$: vào ở trên bao nhiêu thì ra ở dưới bấy nhiêu. 3. Có. Không còn đường khâu thì dải khăn có thể trải phẳng, và mọi cái nhãn có thể nằm ở phía trên. Chỉ tại đường khâu mà các nhãn không khớp được.
:::

## Ghi chú lịch sử

**Hai người và một dải.** Dải vải xoắn nửa vòng mang tên August Ferdinand Möbius. Ông phát hiện ra dải ấy năm 1858, khi đang nghiên cứu một câu hỏi của Viện Hàn lâm Khoa học Paris về các khối có mặt phẳng. Ông có viết một bản khảo cứu về những mặt chỉ có một phía, nhưng mãi sau khi ông mất người ta mới tìm thấy. Nhưng cũng trong năm 1858, Johann Benedict Listing tìm ra cùng dải ấy, và hai người không biết gì về nhau. Listing là người in ra trước, và các nhà viết sử ngày nay cho rằng xét theo cách nào thì ông cũng là người đầu tiên. Nhưng dải vẫn mang tên Möbius.

*Nguồn: J. J. O'Connor và E. F. Robertson, "August Ferdinand Möbius" và "Johann Benedict Listing", MacTutor History of Mathematics.*
