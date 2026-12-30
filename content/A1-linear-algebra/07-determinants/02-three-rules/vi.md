---
title: Ba điều luật của người đo đất
form: 2
quote: "Tôi chẳng chê gì mét vuông. Có điều chưa thấy mét vuông nào cho sữa."
by: "Ông chủ cối xay, người đo ruộng bằng bò"
---

Cứ thứ Hai đầu tháng, bác đo đất phân xử chuyện tranh chấp ruộng đất, và người đang tức nhau thì chẳng bao giờ đến muộn. Mới chín giờ, sân nhà bác đã đầy những láng giềng không thèm chào nhau. Bác đo đất đứng lên một cái thùng gỗ. Cô bé Alice giữ danh sách. Cậu Oliver giữ cái chuông, và được dặn là chỉ rung một lần thôi.

Vụ thứ nhất là về một thửa ruộng nhỏ nằm nghiêng. Bác thợ bánh đi một vòng quanh ruộng, đo hàng rào, bảo là $10{,}8$. Ông thợ may nhân hai cạnh với nhau, bảo là $7{,}07$. Ông chủ cối xay thì đo gì cũng bằng bò, cứ hai ô cỏ là một con bò, nên ông bảo là hai con bò rưỡi. Người nào cũng đo cẩn thận, người nào cũng tin chắc mình đúng.

![Hình 1. Một thửa ruộng và ba người cẩn thận. Hai cạnh của ruộng là (3, 1) và (1, 2).](figs/01-vi.svg)

"Ba người thật thà đã ra ba con số," bác thợ bánh nói, "thì thêm một ông thật thà nữa phỏng có ích gì?"

## Tấm bảng ngoài sân

Bác đo đất chẳng đo gì cả. Bác tự tay rung chuông, làm Oliver hơi tủi, rồi chỉ lên tấm bảng treo trên tường. Trên bảng có ba điều luật. Bảng không dạy cách đo ruộng. Bảng chỉ nói một cách đo tử tế thì phải thế nào.

Thửa ruộng có hai cạnh xuất phát từ một góc. Ta gọi hai cạnh ấy là $\mathbf u$ và $\mathbf v$, mỗi cạnh là một mũi tên. Con số của thửa ruộng viết là $\det(\mathbf u,\mathbf v)$. Đó là **định thức** của ma trận có hai cột là hai mũi tên ấy.

| Điều luật | Nói bằng lời | Viết bằng ký hiệu |
|---|---|---|
| Điều thứ nhất | Giữ yên một cạnh. Cạnh kia dài gấp $k$ lần thì con số cũng gấp $k$ lần. Cạnh kia gồm hai mũi tên nối đuôi nhau thì con số bằng tổng hai con số của hai thửa | $\det(\mathbf u,k\mathbf v)=k\det(\mathbf u,\mathbf v)$ và $\det(\mathbf u,\mathbf v+\mathbf w)=\det(\mathbf u,\mathbf v)+\det(\mathbf u,\mathbf w)$ |
| Điều thứ hai | Hai cạnh trùng nhau (cùng một mũi tên) thì con số là $0$ | $\det(\mathbf u,\mathbf u)=0$ |
| Điều thứ ba | Hình vuông có hai cạnh $(1,0)$ và $(0,1)$ mang con số $1$ | $\det(\mathbf e_1,\mathbf e_2)=1$ |

Điều thứ nhất áp dụng cho cạnh nào cũng được, miễn là cạnh còn lại đứng yên. Ta nói con số ấy **tuyến tính** theo từng cạnh.

Nửa đầu của điều này không ai cãi. Kéo một cạnh dài gấp ba, ta được ba thửa y hệt nằm sát nhau. Nửa sau thì phải nhìn mới thấy. Hai thửa ruộng cùng dựng trên cạnh $(3,0)$. Một thửa ngả tới $(0{,}5;\ 1)$, diện tích $3$. Thửa kia ngả tới $(1;\ 1{,}5)$, diện tích $4{,}5$. Bây giờ đặt mũi tên thứ hai nối vào đầu mũi tên thứ nhất. Thửa mới cao bằng hai thửa cũ cộng lại, nên diện tích là $7{,}5$.

![Hình 2. Hai thửa ruộng trên cùng một cạnh. Nối đuôi nhau thì chiều cao cộng lại, diện tích cũng cộng lại.](figs/02-vi.svg)

Điều thứ hai nói về thửa ruộng mà bờ giậu bên này cũng là bờ giậu bên kia. Chưa ai trồng được gì ở đó. Điều thứ ba trông hiển nhiên đến mức chẳng đáng viết lên bảng, nhưng đã có lần bác đo đất phải nhờ đến điều ấy. Cách đếm bò của ông chủ cối xay theo rất đúng hai điều đầu. Không có điều nào quy định thế nào là $1$ thì chẳng ai bắt bẻ được ông.

## Oliver viết hóa đơn

Vụ thứ nhất tạm gác lại, vì có bác nông dân đang vội. Ruộng của bác có hai cạnh $(3,1)$ và $(1,2)$, tức là năm ô vuông, và bác vừa nới cho cả hai cạnh dài gấp đôi. Tiền thuê tính theo ô. Oliver vốn giỏi nhân đôi. Chưa ai nhờ, cậu đã viết xong hóa đơn mười ô, và bác nông dân cất tờ giấy vào túi nhanh lạ thường.

![Hình 3. Cả hai cạnh dài gấp đôi, và thửa cũ xếp vừa bốn lần.](figs/03-vi.svg)

Bác đo đất đếm được hai mươi. Điều luật thứ nhất mỗi lần chỉ cho động vào một cạnh. Nhân đôi cạnh thứ nhất, năm ô thành mười. Rồi nhân đôi cạnh thứ hai, mười thành hai mươi. Trong không gian có ba cạnh, nhân đôi cả ba thì thể tích gấp $2\times2\times2=8$ lần. Với $n$ cạnh thì gấp $2^n$ lần.

Còn một cái bẫy cùng loại. Cộng hai ma trận tức là động vào cả hai cạnh cùng lúc, mà luật không hề nói gì về việc đó. Thử cộng hình vuông đơn vị vào thửa ruộng, cột với cột. Hai cạnh thành $(4,1)$ và $(1,3)$, con số là $11$, trong khi $5+1$ chỉ có $6$. Người ta gọi bác nông dân để xin lại tờ hóa đơn. Bác đã đi mất, lại còn đi lối tắt.

## Con mèo trên chồng thẻ

Bác đo đất giữ danh thiếp của tất cả những người từng nhờ bác phân xử. Danh thiếp xếp thành một chồng cao trên bàn, và Euclid ngủ trên đó, vì trong phòng không chỗ nào ấm hơn. Bác áp cây thước vào chồng thẻ rồi đẩy thật chậm. Các tấm thẻ trượt lên nhau, cả chồng ngả về phía đông, con mèo cũng đi theo mà không hề thức giấc.

![Hình 4. Chồng thẻ trước và sau khi đẩy. Cạnh dưới u giữ nguyên, v thành v + ku. Mặt trước vẫn rộng như cũ, cao như cũ, nên diện tích không đổi.](figs/04-vi.svg)

Không tấm thẻ nào rộng ra hay dày lên, cũng không ai thêm tấm nào. Vậy mặt trước của chồng thẻ vẫn có diện tích như trước. Nói theo tấm bảng thì đẩy nghĩa là cộng thêm vài lần cạnh đáy $\mathbf u$ vào cạnh $\mathbf v$, và hai điều luật đầu cho biết chuyện gì xảy ra:

$$\det(\mathbf u,\mathbf v+k\mathbf u)=\det(\mathbf u,\mathbf v)+k\det(\mathbf u,\mathbf u)=\det(\mathbf u,\mathbf v)$$

Phần cuối có hai cạnh trùng nhau, nên con số bằng $0$. Đẩy cạnh thứ hai của thửa ruộng từ $(1,2)$ sang $(4,3)$, tức là $(1,2)+(3,1)$, con số là $3\times3-4\times1=5$, vẫn như cũ. Phải đẩy dọc theo cạnh kia. Với chồng thẻ, cạnh kia nằm dọc mặt bàn. Với thửa ruộng, cạnh kia là mũi tên $(3,1)$. Đẩy theo phương khác thì chiều cao tính từ cạnh ấy sẽ khác đi, và diện tích cũng khác.

::: {.verse}
**Con mèo trên chồng thẻ**

| Một chồng thẻ giấy xếp ngay,
| Trên cao mèo ngủ giữa ngày ấm êm.
| Thước đưa một cái thật mềm,
| Chồng nghiêng, chẳng tấm nào thêm, chẳng dày.
| Mèo đi theo thẻ, ngủ say,
| Nằm yên một chỗ, nào hay chuyện gì.
| Tỉnh ra, mèo hỏi thầm thì:
| "Nhà ta ai dám dời đi thế này?"
:::

## Khi hai cạnh đổi chỗ

Tấm bảng không nói chuyện gì xảy ra nếu $\mathbf u$ và $\mathbf v$ đổi chỗ cho nhau. Alice hỏi có phải ai đó quên mất điều thứ tư không. Bác đo đất không đáp, chỉ đưa cho cô cây bút chì.

Lấy thửa ruộng có cả hai cạnh đều là $\mathbf u+\mathbf v$. Thửa ấy bẹp thành một đoạn thẳng. Theo điều thứ hai, con số của thửa ấy là $0$. Theo điều thứ nhất, ta được phép tách mỗi cạnh thành hai mũi tên, và một thửa thành bốn.

![Hình 5. Thửa ruộng bẹp có hai cạnh trùng nhau, tách làm bốn. Cả bốn cộng lại bằng 0, trong đó hai thửa đã bằng 0 sẵn.](figs/05-vi.svg)

Hai trong bốn thửa có hai cạnh trùng nhau, nên bằng $0$. Vậy hai thửa còn lại phải triệt tiêu nhau:

$$\det(\mathbf v,\mathbf u)=-\det(\mathbf u,\mathbf v)$$

Không cần điều luật thứ tư. Dấu buộc phải đổi, nếu không thì hai điều luật đầu sẽ mâu thuẫn với nhau. Cũng vì thế mà bác đo đất chấp nhận cả số âm. Trên cạnh $(3,0)$, đặt một mũi tên đi lên rồi nối một mũi tên đi xuống: $(1,2)$ và $(1,-1)$. Hai mũi tên đưa ta tới $(2,1)$.

![Hình 6. Mũi tên thứ hai đi xuống. Thửa 3 ô nằm dưới đường đáy phải trừ đi: 6 − 3 = 3.](figs/06-vi.svg)

Thửa lớn có $6$ ô, thửa ở dưới có $3$ ô, còn thửa ta cần chỉ có $3$. Cộng cho đúng thì thửa ở dưới phải tính là $-3$. Vậy dấu cho biết thửa ruộng nằm ở phía nào của $\mathbf u$. Ai không chịu dấu trừ thì phải bỏ luôn điều luật thứ nhất.

## Không ai được chọn

Giờ đến câu hỏi của bác thợ bánh. Giả sử có một người giữ đúng ba điều luật. Ta không cần biết ông đo bằng cách nào. Cứ đưa cho ông thửa ruộng có hai cạnh $(3,1)$ và $(1,2)$, rồi ta sẽ nói trước đáp số của ông.

Gọi $\mathbf e_1$ là một bước sang đông, $\mathbf e_2$ là một bước lên bắc. Cạnh thứ nhất là $3\mathbf e_1+\mathbf e_2$, cạnh thứ hai là $\mathbf e_1+2\mathbf e_2$. Điều luật thứ nhất tách thửa ruộng thành bốn phần.

| Lấy từ cạnh thứ nhất | Lấy từ cạnh thứ hai | Phần | Con số |
|---|---|---|---:|
| $3$ bước đông | $1$ bước đông | $3\times1\times\det(\mathbf e_1,\mathbf e_1)$ | 0 |
| $3$ bước đông | $2$ bước bắc | $3\times2\times\det(\mathbf e_1,\mathbf e_2)$ | 6 |
| $1$ bước bắc | $1$ bước đông | $1\times1\times\det(\mathbf e_2,\mathbf e_1)$ | −1 |
| $1$ bước bắc | $2$ bước bắc | $1\times2\times\det(\mathbf e_2,\mathbf e_2)$ | 0 |
| **Thửa ruộng** | | | **5** |

Suốt phép tính ấy, ông chẳng được tự chọn con số nào. Thay bốn số bằng bốn chữ, cũng những bước đó cho ra $ad-bc$. Vậy hai người cùng giữ ba điều luật thì bao giờ cũng ra một con số. Công thức không phải là mẹo ai đó tình cờ nghĩ ra. Đó là thứ duy nhất mà tấm bảng cho phép.

Với ba cạnh hay ba mươi cạnh cũng vậy: ba điều luật chỉ chừa chỗ cho một con số. Còn con số ấy có tồn tại hay không lại là chuyện khác. Với hai cạnh thì có, vì $ad-bc$ giữ đúng cả ba điều. Với nhiều cạnh hơn, phải có người viết ra một công thức rồi kiểm tra, và truyện 7.4 sẽ làm việc đó.

Bây giờ thì vụ thứ nhất xử xong trong bốn phút.

| Người đo | Con số cho thửa ruộng | Một điều bị phạm |
|---|---:|---|
| Bác thợ bánh, theo hàng rào | 10,8 | Điều thứ nhất. Nhân đôi cạnh dài, bác được 17,1 chứ không phải hai lần 10,8 |
| Ông thợ may, cạnh nhân cạnh | 7,07 | Điều thứ hai. Với hai cạnh trùng nhau (3, 1) và (3, 1), mỗi cạnh dài √10, ông được 10 |
| Ông chủ cối xay, theo bò | 2,5 | Điều thứ ba. Một ô vuông chỉ được nửa con bò |
| Tấm bảng | 5 | Không phạm điều nào |

Ông chủ cối xay gần đúng nhất. Trong phép tính vừa rồi, điều thứ ba chỉ dùng đến ở bước cuối, khi ta viết $1$ cho hình vuông đơn vị. Ai giữ đúng hai điều đầu thì được $5$ lần con số của chính mình cho hình vuông ấy. Với ông chủ cối xay là $5\times\tfrac12$, nên ông chỉ việc nhân số bò với hai. Bác thợ bánh và ông thợ may có đo thật, đo kỹ là khác, nhưng thứ họ đo không phải là đất. Tấm bảng có ích là ở chỗ ấy. Có ai mang đến một cách đo mới, không cần đem ra thử trên từng thửa ruộng. Chỉ cần hỏi cách đo ấy có giữ đúng ba điều luật hay không.

## Con đường đã đi

![Hình 7. Bắt đầu từ ba điều luật. Những điều còn lại đều suy ra từ đó.](figs/07-vi.svg)

Khi sân đã vắng, Alice chép tấm bảng vào sổ. Có vần thì dễ nhớ hơn:

::: {.verse}
**Tấm bảng ngoài sân**

| Kéo một bờ gấp ba,
| Ruộng cũng gấp ba lần.
| Chặt một bờ làm hai,
| Cộng lại đủ hai phần.
|
| Hai bờ mà trùng khít,
| Ở giữa chẳng có gì.
| Một ô vuông là một,
| Không ai được bớt đi.
|
| Ba luật sinh luật khác:
| Đẩy nghiêng, ruộng vẫn nguyên.
| Hai bờ mà đổi chỗ,
| Dấu trừ liền hiện lên.
|
| Ai theo đủ ba luật,
| Quê ở tận đâu đâu,
| Dẫu cãi cho khản cổ
| Cũng ra số như nhau.
:::

Trên bàn chỉ còn một tờ giấy. Có một kho thóc do một ông không ưa góc vuông xây nên, và chủ kho muốn biết trong đó chứa được bao nhiêu thóc. Tách kho ra từng phần như đã tách thửa ruộng thì được hai mươi bảy phần. Nhưng con mèo vừa được dời đi cả một quãng mà chồng giấy không hao tấm nào. Liệu có thể đẩy cho cái kho đứng thẳng lên không?

## Bí mật toán học

> **Định thức theo ba điều luật.** Với mỗi $n$, có đúng một quy tắc gán cho mỗi ma trận $n\times n$ có các cột $\mathbf a_1,\dots,\mathbf a_n$ một số $\det(\mathbf a_1,\dots,\mathbf a_n)$ thỏa mãn ba điều:
>
> 1. Tuyến tính theo từng cột khi các cột khác giữ nguyên.
> 2. Bằng $0$ nếu có hai cột bằng nhau.
> 3. $\det I=1$.
>
> **Những điều suy ra.** Đổi chỗ hai cột thì định thức đổi dấu. Cộng vào một cột một bội của cột khác thì định thức không đổi. Có một cột toàn số $0$ thì định thức bằng $0$.
>
> **Những điều không suy ra được.** $\det(cA)=c^n\det A$, còn $\det(A+B)$ nói chung khác $\det A+\det B$.

Chữ $n$ là số cột, và $\mathbf a_1$ là cột thứ nhất. $I$ là ma trận đơn vị, có các cột là những bước đơn vị, chẳng hạn trong mặt phẳng là $(1,0)$ và $(0,1)$. Khung trên nói "có đúng một". Truyện này cho thấy với $n=2$ thì không thể có hai. Với $n$ lớn hơn, truyện 7.3 tìm ra con số ấy từng bước một, còn truyện 7.4 cho thấy con số ấy tồn tại. Nhiều sách lấy việc đổi dấu khi đổi chỗ hai cột làm điều luật thứ hai. Với các số thông thường, hai cách nói ấy như nhau: đổi chỗ hai cột bằng nhau thì chẳng có gì khác, vậy mà dấu phải đổi, và chỉ có số $0$ là bằng số đối của chính mình. Còn cột toàn số $0$ thì bằng $0$ nhân với chính cột ấy, nên theo điều thứ nhất, định thức cũng là $0$ nhân với một số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Điều thứ nhất | Hai thửa nối đuôi nhau trên một cạnh | Tách thửa ruộng thành những phần dễ tính |
| Điều thứ hai | Ruộng có bờ giậu bên này cũng là bờ giậu bên kia | Nhận ra ngay định thức bằng 0 |
| Điều thứ ba | Một ô là một, không phải nửa con bò | Quy định đơn vị |
| Đẩy nghiêng | Chồng thẻ ngả sang một bên | Làm thửa ruộng đơn giản hơn mà giữ nguyên diện tích |
| Đổi chỗ | Bốn phần cộng lại bằng 0 | Biết khi nào dấu phải đổi |
| Chỉ một con số | Ba người láng giềng, một tấm bảng | Xét một cách đo mới mà không phải thử trên mọi thửa ruộng |

## Thử nghĩ xem

1. Tính định thức của ma trận có hai cột $(0,2)$ và $(3,0)$. Chỉ dùng ba điều luật và những điều suy ra từ đó.
2. Bác đo đất đẩy mảnh vườn mười lần dọc theo cạnh thứ nhất. Cạnh thứ hai thành $(1,2)+10\,(3,1)=(31,12)$, dài tới $33{,}2$ đơn vị. Trước kia vườn cần năm bao hạt, bây giờ cần mấy bao?
3. Một căn phòng có ba cạnh, cạnh thứ ba bằng tổng hai cạnh kia. Căn phòng có thể tích bao nhiêu, vì sao?

::: {.answers}
**Lời giải.** 1. Hai cột là $2\mathbf e_2$ và $3\mathbf e_1$. Điều thứ nhất cho đưa thừa số $2\times3=6$ ra ngoài. Còn lại $\det(\mathbf e_2,\mathbf e_1)=-1$, vì hai bước đơn vị đã đổi chỗ. Đáp số là $-6$. 2. Vẫn năm bao. Cạnh thì dài ra, nhưng mảnh vườn cũng mỏng đi, và mỗi lần đẩy dọc theo cạnh thứ nhất đều giữ nguyên diện tích. 3. Bằng $0$. Theo điều thứ nhất, $\det(\mathbf u,\mathbf v,\mathbf u+\mathbf v)=\det(\mathbf u,\mathbf v,\mathbf u)+\det(\mathbf u,\mathbf v,\mathbf v)$, mà phần nào cũng có hai cạnh trùng nhau. Cạnh thứ ba nằm ngay trên nền, nên căn phòng không có chiều cao.
:::

## Ghi chú lịch sử

**Chia đất theo hàng rào.** Khoảng 1500 năm trước, triết gia Proclus viết một cuốn sách bình chú Euclid. Ông nhận xét rằng có người đánh giá thành phố lớn hay nhỏ bằng độ dài tường thành. Ông còn kể về những người cùng thời sống chung và chia nhau ruộng đất. Có kẻ nhường cho bạn mảnh đất có chu vi dài hơn, còn mình giữ mảnh có diện tích lớn hơn. Thế mà họ còn được khen là thật thà. Bác thợ bánh trong sân cũng đo theo kiểu ấy. Chu vi dài hơn không có nghĩa là nhiều đất hơn.

*Nguồn: T. L. Heath, "The Thirteen Books of Euclid's Elements", tập 1, chú thích cho Mệnh đề I.37, trang 332 và 333.*
