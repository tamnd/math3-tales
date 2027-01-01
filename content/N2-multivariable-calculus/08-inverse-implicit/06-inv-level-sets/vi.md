---
title: Đường mức tự cắt mình
form: 2
quote: "Cả buổi sáng chúng tôi là hai. Đến trưa thì chúng tôi gặp một đôi ủng, và từ đó chúng tôi là một."
by: "Một vũng nước, sau nhà gỗ"
---

Sách địa lý của Oliver viết rằng các đường mức không bao giờ cắt nhau, và cậu đã gạch chân câu ấy.

Cho nên khi con ruồi dừng ở cái đèo và cậu đưa mắt nhìn theo, cậu thấy ngay là tấm bản đồ lớn trên tường vẽ sai. Hai nhánh của đường mức $1200$ mét chạy xuyên qua nhau ở đó. Oliver vốn hay giúp người. Cậu lấy cục tẩy, trèo lên ghế và xóa chỗ cắt nhau đi. Giờ trên bản đồ có một lỗ trắng nhỏ, quanh nó là bốn đầu đường cụt.

Cô Sevlumma xách cái xô bước vào, nhìn cái lỗ một lúc lâu rồi đưa cho cậu cây bút chì của mình. "Tốt," cô nói. "Vậy cháu vẽ lại cho đúng đi." Làm sao nối bốn đầu đường mà không để chúng cắt nhau? Và nếu sách viết đúng thì chỗ cắt nhau ấy ở đâu ra?

## Bốn đầu đường và một cái lỗ

Trên bản đồ này, tính bằng kilômét từ nhà gỗ, độ cao là $1200+100\,\bigl(p(x)+p(y)\bigr)$ với $p(t)=3t-t^3$. Vậy đường mức $1200$ mét là nơi $p(x)+p(y)=0$. Tổng này viết được thành một tích:

$$3x-x^3+3y-y^3=(x+y)\,(3-x^2+xy-y^2).$$

Một tích bằng $0$ khi một trong các thừa số bằng $0$. Thừa số thứ nhất cho đường thẳng $y=-x$, thừa số thứ hai cho một cái vòng dẹt, tức là một elip. Cả hai thuộc cùng một độ cao, và chúng gặp nhau ở nơi $y=-x$ và $3-3x^2=0$, tức là tại $(1;\ -1)$ và $(-1;\ 1)$. Đó là hai cái đèo.

![Hình 1. Toàn bộ đường mức 1200 mét: một đường thẳng đi qua nhà gỗ và một cái vòng. Chúng gặp nhau ở hai đèo, ngoài ra không gặp ở đâu nữa.](figs/01-vi.svg)

Giờ hãy nhìn cái lỗ quanh đèo $(1;\ -1)$. Chỉ có hai cách nối bốn đầu đường mà không cắt nhau, là hình bên trái và hình bên phải trong Hình 2. Cách thứ nhất có một nhánh bên trái và một nhánh bên phải, cách thứ hai có một nhánh trên và một nhánh dưới. Oliver vẽ thử cách thứ nhất, thật nhẹ tay. Alice tra xem những đường như thế nằm ở độ cao nào. Từ đèo đi về bắc hay về nam thì đất lên dốc, đi về đông hay về tây thì đất xuống dốc. Hai nhánh của Oliver chạy trên vùng đất quá thấp. Chúng thuộc về $1190$ mét, còn cách nối kia thuộc về $1210$.

![Hình 2. Vùng đất quanh đèo (1; −1), vẽ ba lần. Ở 1190 mét, đường mức có một nhánh trái và một nhánh phải, ở 1210 có một nhánh dưới và một nhánh trên. Ở 1200, cả bốn đầu đường đều chạy vào đèo.](figs/02-vi.svg)

Nằm đúng giữa hai kiểu ấy là chỗ cắt nhau. Oliver vẽ nó lại, và câu trong sách vẫn giữ được, chỉ thêm vài chữ. Hai đường mức ở hai độ cao *khác nhau* không bao giờ cắt nhau, vì mỗi chỗ chỉ có một độ cao. Còn một đường mức thì có thể gặp lại chính mình.

"Thế thì ở đâu cũng có thể xảy ra," Oliver nói, "và cháu phải soi từng xentimét của bản đồ." Có phải vậy không?

## Mũi tên biết điều gì

Tại mỗi chỗ, hai độ dốc làm thành mũi tên của Chương 4, tức gradient. Nó chỉ về phía đất lên dốc nhanh nhất. Trong truyện về trạm điện báo ta đã thấy: nếu một trong hai độ dốc khác $0$ thì quanh chỗ ấy đường mức là một bảng kê. Mỗi $x$ có một $y$, hoặc mỗi $y$ có một $x$.

Một bảng kê thì không tự cắt mình. Giả sử ở quanh chỗ ấy mỗi $x$ có đúng một $y$. Nhánh thứ hai sẽ chạy đi đâu? Nếu nó rẽ sang bên thì một đường thẳng đứng ở bên ấy gặp cả hai nhánh. Nếu nó chạy thẳng lên thẳng xuống thì chính đường thẳng đứng qua chỗ ấy gặp nó nhiều lần. Cả hai lần, một $x$ có hơn một $y$. Nếu bảng kê thuộc loại kia thì cứ xoay tấm bản đồ rồi nói y như vậy. Cho nên nơi nào mũi tên khác $0$ thì chỉ có một đường trơn đi qua, và Oliver khỏi cần soi. Cậu chỉ phải đến những chỗ mũi tên bằng $0$. Ở đây hai độ dốc là $300(1-x^2)$ và $300(1-y^2)$, cả hai cùng bằng $0$ chỉ khi $x=\pm1$ và $y=\pm1$. Cả bản đồ có bốn chỗ như thế: hai cái đèo, đỉnh núi và chỗ trũng ở $(-1;\ -1)$.

| Chỗ | Độ cao | Mũi tên | Đường mức quanh đó |
|---|---|---|---|
| nhà gỗ $(0;\ 0)$ | $1200$ | $(300;\ 300)$ | một đường trơn |
| $(\sqrt3;\ 0)$ | $1200$ | $(-600;\ 300)$ | một đường trơn |
| đèo $(1;\ -1)$ | $1200$ | $(0;\ 0)$ | một chỗ cắt nhau |
| đỉnh $(1;\ 1)$ | $1600$ | $(0;\ 0)$ | một điểm đơn độc |

Chỗ mà mũi tên khác $0$ gọi là **điểm chính quy**. Những chỗ còn lại là điểm dừng, các nơi bằng phẳng của Chương 7.

Nhưng mũi tên bằng $0$ không có nghĩa là "cắt nhau". Ở đỉnh núi, đường mức $1600$ mét chỉ là một chấm, vì mọi thứ quanh nó đều thấp hơn. Còn nếu lấy quy tắc $(x-y)^2=0$ thì mũi tên bằng $0$ ở khắp nơi trên đó, vậy mà ta vẫn chỉ thấy một đường thẳng duy nhất. Nơi nào mũi tên bằng $0$ thì phải đến tận nơi mà xem.

![Hình 3. Ba chỗ cùng với mũi tên của chúng. Ở bên trái, mũi tên vuông góc với đường mức duy nhất. Ở đèo và ở đỉnh không có mũi tên, và hai nơi trông khác hẳn nhau.](figs/03-vi.svg)

## Hai vũng nước và một đôi ủng

Cô Sevlumma xách xô vào là vì mái nhà dột. Sau nhà gỗ, nước mưa đọng thành hai vũng, và giữa hai vũng là đôi ủng của Oliver. Cô biết rõ cái sân này, vì cô từng đo nó cho quen tay. Cách đôi ủng $x$ bước về đông và $y$ bước về bắc, mặt đất có độ cao

$$F(x,y)=(x^2+y^2)^2-2\,(x^2-y^2),$$

tính bằng gang tay. Chỗ đôi ủng có độ cao $0$, còn hai chỗ sâu nhất là $(1;\ 0)$ và $(-1;\ 0)$, thấp hơn một gang. Mép nước là một đường mức của cái sân, và khi nước dâng, ta được xem tất cả, hết đường này đến đường khác.

![Hình 4. Nước trong sân ở bốn độ cao. Ở −1 sân còn khô, chỉ có hai điểm sắp ướt đầu tiên. Ở −0,6 có hai vũng, ở 0 chúng chạm nhau tại chỗ đôi ủng, ở 0,6 chỉ còn một vũng. Chấm đen là chỗ ấy, còn đôi ủng thì vẽ ở bên cạnh.](figs/04-vi.svg)

Mũi tên của cái sân là

$$\bigl(\,4x\,(x^2+y^2-1);\ \ 4y\,(x^2+y^2+1)\,\bigr).$$

Số thứ hai bằng $0$ chỉ khi $y=0$, vì cái ngoặc ít nhất là $1$. Khi ấy số thứ nhất là $4x(x^2-1)$, và nó bằng $0$ khi $x=0$, $x=1$ và $x=-1$. Vậy mũi tên chỉ biến mất ở chỗ đôi ủng và ở hai chỗ sâu nhất, và chỉ hai độ cao $0$ và $-1$ có những chỗ như thế.

| Độ cao của nước | Những chỗ trên mép nước có mũi tên bằng $0$ | Mép nước |
|---|---|---|
| $-1$ | $(1;\ 0)$ và $(-1;\ 0)$ | hai điểm |
| $-0{,}6$ | không có | hai vòng trơn |
| $0$ | $(0;\ 0)$ | hình số tám |
| $0{,}6$ | không có | một vòng trơn |

Lúc nước ở độ cao $0$, Alice đứng bên cửa sổ nhìn đầu bên kia của vũng nước. Mép nước ở đó tròn trịa, gọn gàng chẳng chê vào đâu được. Nhưng đó mới chỉ là một đoạn. Mép nước chỉ trơn suốt cả vòng khi không chỗ nào trên nó có mũi tên bằng $0$. Lúc ấy độ cao đó gọi là **giá trị chính quy**. Trong sân, mọi độ cao đều là giá trị chính quy, trừ $0$ và $-1$.

Nhờ vậy ta đỡ được khối việc, mà không riêng gì với vũng nước. Ai xây đập cũng muốn biết nước lên đến đâu thì hai thung lũng nhập thành một hồ. Người ấy không cần vẽ bờ hồ cho từng xentimét. Chỉ cần tìm những chỗ bằng phẳng giữa hai thung lũng. Chỗ thấp nhất mà nước tràn được từ thung lũng này sang thung lũng kia sẽ cho độ cao ấy. Giữa hai độ cao như thế, không có gì tách ra hay nhập lại. Đó là một định lý, và ở đây ta tạm tin.

## Tấm ván trên quả trứng

Với ba con số, một điều kiện để lại cho ta một mặt. Hãy lấy quả trứng Alice sắp bóc cho bữa tối. Đo từ tâm, vỏ của nó theo quy tắc

$$x^2+2y^2+3z^2=6,$$

và chỗ $(1;\ 1;\ 1)$ nằm trên vỏ. Mũi tên là $(2x;\ 4y;\ 6z)$, ở đây là $(2;\ 4;\ 6)$. Nó chỉ bằng $0$ ở chính tâm quả trứng, mà vỏ thì không đi qua đó. Vậy $6$ là một giá trị chính quy, và vỏ trứng trơn khắp nơi.

Giờ đặt một tấm ván nhỏ lên quả trứng tại $(1;\ 1;\ 1)$. Nó nằm theo những hướng nào? Nếu từ chỗ này ta đi một đoạn nhỏ $(v_1;\ v_2;\ v_3)$ thì vế trái thay đổi khoảng $2v_1+4v_2+6v_3$. Muốn ở lại trên vỏ, ta phải chọn hướng không làm gì thay đổi:

$$2v_1+4v_2+6v_3=0.$$

Hai hướng như thế là $(2;\ -1;\ 0)$ và $(3;\ 0;\ -1)$. Đi một phần mười theo hướng thứ nhất, đến $(1{,}2;\ 0{,}9;\ 1)$. Thay vì $6$ ta được $6{,}06$. Đi một phần trăm thì được $6{,}0006$. Nhưng đi một phần mười theo hướng $(1;\ 1;\ 1)$ thì được $7{,}26$, và thế là đã rời quả trứng.

Tất cả những hướng không làm vế trái thay đổi họp thành một mặt phẳng, gọi là **không gian tiếp xúc** của vỏ trứng tại chỗ này. Tấm ván chính là mặt phẳng đó, đặt qua $(1;\ 1;\ 1)$, và khi ấy nó gọi là mặt phẳng tiếp xúc. Quy tắc của nó là $x+2y+3z=6$.

![Hình 5. Bên trái: quả trứng với tấm ván và mũi tên (2; 4; 6) tại (1; 1; 1), mũi tên vẽ ngắn lại. Bên phải: lát cắt ở độ cao z = 1. Ở đó tấm ván là đường thẳng x + 2y = 3.](figs/05-vi.svg)

Để tìm tấm ván, ta chẳng cần công thức cho độ cao của vỏ trứng. Với hai điều kiện cùng lúc cũng vậy. Trên cái vòng của truyện trước, mỗi điều kiện có mũi tên riêng, tại chỗ con ruồi là $(2;\ 4;\ 2)$ và $(1;\ 1;\ 1)$. Hướng $(1;\ 0;\ -1)$ không làm điều kiện nào thay đổi, vì $2-2=0$ và $1-1=0$, và con ruồi đã bò đúng theo hướng ấy. Có hai điều kiện thì hai mũi tên cùng khác $0$ vẫn chưa đủ. Chúng còn phải nằm trên hai đường thẳng khác nhau. Khi quả cầu chỉ vừa chạm mặt phẳng, hai mũi tên nằm trên cùng một đường thẳng, và chỉ còn lại đúng một điểm.

## Con đường đã đi

![Hình 6. Mũi tên tại một chỗ của đường mức cho ta biết gì. Bên trái: có thể yên tâm. Bên phải: phải đến tận nơi mà xem.](figs/06-vi.svg)

::: {.verse}
**Hai vũng nước**

| Mưa rơi, hai chấm hai nơi,
| Thành đôi vũng nước cứ khơi rộng dần.
| Chạm nhau đúng chỉ một lần,
| Mưa thêm hạt nữa, hết phân đôi bờ.
|
| Mũi tên còn đấy, khỏi ngờ:
| Một đường qua đó, chẳng nhờ ai coi.
| Mũi tên ngủ mất, bạn ơi,
| Xin ra tận chỗ, đừng ngồi đoán quanh.
:::

Oliver ra tận chỗ mà xem. Đôi ủng của cậu đứng giữa vũng nước, và mỗi chiếc lại đựng một vũng riêng.

Bữa tối có trứng, nhưng tủ thức ăn đã khóa. "Chìa khóa nằm dưới sàn," cô Sevlumma nói, rồi đọc trong cuốn sách của nhà gỗ: "Từ góc nhà có cái bàn đến đó là hai bước dài theo đường thẳng. Còn số bước về đông nhân với số bước về bắc thì bằng một." Đó là hai quy tắc, và mỗi quy tắc là một đường trên sàn nhà. Chúng cắt nhau ở đâu thì phải cạy sàn ở đó. Chỗ ấy có hai số nào?

## Bí mật toán học

> **Điểm chính quy:** cho $F$ thuộc lớp $C^1$ từ một tập mở của $\mathbb R^n$ vào $\mathbb R^m$, với $m < n$. Điểm $a$ là chính quy nếu ma trận Jacobi $DF(a)$ có hạng $m$. Với một điều kiện, điều đó nghĩa là $\nabla F(a)\ne0$.
>
> **Giá trị chính quy:** $c$ là giá trị chính quy nếu mọi điểm của tập mức $F=c$ đều chính quy.
>
> **Tập mức quanh một điểm chính quy:** quanh điểm chính quy $a$, tập mức đi qua $a$ là đồ thị của một ánh xạ thuộc lớp $C^1$. Nghĩa là có $n-m$ tọa độ dẫn đường, còn $m$ tọa độ kia đi theo chúng như trong một bảng kê.
>
> **Không gian tiếp xúc:** vận tốc tại $a$ của tất cả các đường cong lớp $C^1$ nằm trong tập mức và đi qua điểm chính quy $a$ đúng là các vector $v$ có $DF(a)\,v=0$. Chúng làm thành một không gian có số chiều $n-m$, là hạt nhân của $DF(a)$.

Ký hiệu $\nabla F$ là gradient, tức mũi tên. Hạng là số hàng độc lập, như trong Tập A1. Nếu hạng bằng $m$ thì có $m$ cột nào đó có định thức khác $0$, và định lý hàm ẩn của truyện trước cho ta câu thứ ba. Ở câu thứ tư, một nửa là quy tắc đạo hàm của hàm hợp: dọc theo một đường cong $\gamma$ trong tập mức, $F(\gamma(t))=c$ không thay đổi, nên $DF(a)\,\gamma'(0)=0$. Với nửa kia, lấy một $v$ có $DF(a)\,v=0$. Ta để các số dẫn đường đi thẳng với phần của chúng trong $v$. Những số kia đi theo bảng kê, và theo công thức độ dốc của nó thì chúng có đúng phần còn lại của $v$.

Tại một điểm không chính quy, câu cuối có thể sai. Ở cái đèo, cả hai độ dốc đều bằng $0$, nên bảng độ dốc biến mọi hướng thành $0$. Nhưng đường mức $1200$ mét chỉ rời đèo theo hướng của hai nhánh, $(1;\ -1)$ và $(1;\ 1)$, cùng hai hướng ngược lại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Điểm chính quy | Mũi tên vuông góc với một đường duy nhất | Biết chắc ở đây không có gì cắt nhau |
| Mũi tên bằng $0$ | Cái lỗ trên bản đồ | Tìm ra vài chỗ cần đến tận nơi xem |
| Giá trị chính quy | Mép nước khi không ai gặp ai | Biết cả tập mức đều trơn |
| Không gian tiếp xúc | Tấm ván trên quả trứng | Tìm những hướng ở lại trên mặt |

## Thử nghĩ xem

1. Mũi tên của $F(x,y)=x^3-3x-y^2$ bằng $0$ ở những chỗ nào, và $F$ có hai giá trị nào ở đó? Với những giá trị $c$ nào bạn chắc chắn rằng $F=c$ trơn khắp nơi?
2. Tấm ván trên quả trứng tại $(\sqrt6;\ 0;\ 0)$ có quy tắc gì?
3. Quy tắc $x^2+y^2-z^2=0$ cho hai cái ốc quế chạm nhau ở chóp. Mũi tên bằng $0$ ở đâu? Có đặt được lên chỗ ấy một tấm ván tiếp xúc với hai ốc quế như với quả trứng không?

::: {.answers}
**Lời giải.** 1. Mũi tên là $(3x^2-3;\ -2y)$. Nó bằng $0$ tại $(1;\ 0)$, ở đó $F=-2$, và tại $(-1;\ 0)$, ở đó $F=2$. Với mọi $c$ khác $-2$ và $2$ thì ta chắc chắn được. 2. Mũi tên là $(2\sqrt6;\ 0;\ 0)$, nên các hướng cần tìm có $v_1=0$, và tấm ván là $x=\sqrt6$. 3. Mũi tên $(2x;\ 2y;\ -2z)$ chỉ bằng $0$ ở chóp $(0;\ 0;\ 0)$. Ở đó các đường cong trên hai ốc quế chạy theo đủ mọi hướng của chính mặt ốc quế, và những hướng ấy không làm thành một mặt phẳng. Vậy không có tấm ván nào vừa.
:::

## Ghi chú lịch sử

**Biển dâng lên.** Tháng 12 năm 1870, tạp chí Philosophical Magazine in một bức thư của James Clerk Maxwell, nhan đề "On Hills and Dales", nghĩa là "Về đồi và thung lũng". Trong đó ông cho một mặt nước dâng từ từ xuyên qua trái đất. Ở chỗ thấp nhất, vùng ngập đầu tiên hiện ra, rồi đến những vùng khác. Hai vùng có thể lớn dần cho đến khi gặp nhau và nhập làm một. Theo ông, đường mức qua chỗ gặp nhau là một đường kín có một điểm kép, và ông gọi chỗ ấy là Bar, nghĩa là dải chắn. Cuối cùng, những mẩu đất khô còn lại co thành điểm, đó là các đỉnh. Trong thư gửi tòa soạn, ông nói thêm rằng giáo sư Cayley đã tìm ra phần lớn những điều này từ năm 1859. Mọi biến cố trong câu chuyện ấy đều xảy ra ở những độ cao không phải là giá trị chính quy.

*Nguồn: J. C. Maxwell, "On Hills and Dales", Philosophical Magazine, tháng 12 năm 1870, in lại trong Scientific Papers, tập 2.*

**Dải ruy băng và một điều lầm về mặt trời.** Hình số tám trong sân có tên riêng. Năm 1694, Jacob Bernoulli mô tả nó trên tờ Acta Eruditorum. Nó giống số tám, hay cái nơ thắt bằng ruy băng, và ông gọi nó là *lemniscus*, tức dải băng rủ. Ông không biết rằng từ năm 1680 Giovanni Cassini đã có cả họ đường cong này: những đường mà tích hai khoảng cách đến hai điểm cố định luôn không đổi. Cassini tin rằng mặt trời chạy quanh trái đất trên một đường như thế. Nếu hai điểm cố định là hai chỗ sâu nhất của cái sân thì các đường cong của ông đúng là những mép nước.

*Nguồn: "Lemniscate of Bernoulli" và "Cassinian Ovals", Famous Curves Index, MacTutor.*
