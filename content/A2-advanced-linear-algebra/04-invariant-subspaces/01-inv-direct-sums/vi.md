---
title: Ba hành lang trên một mặt phẳng
form: 2
quote: "Hành lang là một căn phòng mãi chưa quyết được mình nên nằm ở đâu."
by: "Dunmirra, quản đốc Xưởng Tối"
---

Ở Xưởng Tối, bữa trưa được mang đi theo địa chỉ, vì trong bóng tối chẳng ai nhìn ra ai đang đói. Xưởng Tối là những gian hầm mà các Nhà Đo Đạc Đầu Tiên đã đục vào lòng đá, bên dưới Thung lũng Cỗ Máy. Dưới ấy đèn rất thưa, mỗi ngọn chỉ soi được chừng ba bước chân.

Alice và Oliver theo giáo sư Abel xuống đây với một câu hỏi. Trong một cỗ máy, có bộ phận nào không bao giờ phải hỏi đến những bộ phận khác không? Bà Dunmirra, quản đốc của xưởng, nhắm mắt lại nghĩ. Khi nghe máy chạy bà cũng nhắm mắt như thế, tiếp khách thì bà cũng chẳng làm khác. Câu hỏi hay đấy, bà bảo. Nhưng muốn hỏi từng bộ phận làm gì thì trước hết phải nói được đâu là bộ phận này, đâu là bộ phận kia. Mà chuyện đó thì hai cháu có thể vừa đưa cơm vừa tập.

Bà dẫn hai bạn tới gian phòng có những cánh cửa chống cháy. Đó là một mặt sàn rộng, bằng phẳng, chính giữa có một ngọn đèn. Hai dải gạch sáng màu chạy qua chân đèn rồi mất hút vào bóng tối ở cả hai đầu. Người ta gọi đó là hành lang, dù chẳng có bức tường nào. (Xây tường ở nơi không ai nhìn thấy tường thì phí gạch.) Đâu đó ngoài kia có những người đang ngồi đợi súp. Làm sao chỉ đường cho một vị khách tới gặp người mà khách không nhìn thấy?

## Địa chỉ là một chuyến đi

Chỉ cần đưa cho khách một mẩu giấy ghi hai con số. Hành lang A chạy theo $(1;\ 0)$, tức là một bước sang phải. Hành lang B chạy theo $(0;\ 1)$, tức là một bước tới trước. Gặp dấu trừ thì đi ngược lại. Mẩu giấy "3 và 2" có nghĩa là: đi 3 lần A, rồi đi 2 lần B, và bạn sẽ đứng ở chỗ $(3;\ 2)$. Đi xong phần A thì bạn không còn đứng trên dải gạch của B nữa. Không sao: bạn đi song song với B, cùng một hướng. Ngọn đèn ở chỗ $(0;\ 0)$.

A và B cũng chẳng phải cặp gì đặc biệt. Trong phòng còn một hành lang nữa, hành lang C, chạy chéo theo $(1;\ 1)$. Giả sử hôm nay chỉ có A và C sáng đèn. Mẩu giấy nào dẫn tới $(3;\ 2)$? Alice nhìn số thứ hai trước. Đi dọc A thì số thứ hai không đổi, nên C phải lo hết phần ấy, và phải đi C đúng 2 lần. Như thế mới tới $(2;\ 2)$. Còn thiếu một bước, A bù vào:

$$(3;\ 2)=1\cdot(1;\ 0)+2\cdot(1;\ 1)$$

![Hình 1. Hai cách ghi địa chỉ cho chỗ (3; 2). Bên trái dùng hành lang A và B, bên phải dùng A và C.](figs/01-vi.svg)

| Chỗ | Giấy ghi theo A và B | Giấy ghi theo A và C |
|---|---:|---:|
| $(3;\ 2)$ | 3 và 2 | 1 và 2 |
| $(1;\ 1)$ | 1 và 1 | 0 và 1 |
| $(0;\ 1)$ | 0 và 1 | −1 và 1 |

Chọn cặp hành lang khác thì con số trên giấy cũng khác. Nhưng đã chọn xong một cặp thì mỗi chỗ chỉ có đúng một mẩu giấy, vì suốt lúc tìm, Alice chẳng có gì để chọn.

Bây giờ đến những từ mà sách giáo khoa dùng. Mỗi chỗ là một vector. Mỗi hành lang là một không gian con: cộng hai đoạn đường dọc theo hành lang, hay kéo giãn một đoạn, ta vẫn còn ở trên hành lang ấy (A1, Chương 4). **Tổng** của nhiều không gian con là tập hợp mọi chỗ tới được khi đi trong mỗi không gian con một đoạn. Vì thế tổng của A và C là cả mặt sàn, chứ không chỉ gồm hai dải gạch. Nếu mỗi chỗ thuộc tổng ấy chỉ có một địa chỉ, ta gọi đó là **tổng trực tiếp**, và khoanh một vòng tròn quanh dấu cộng: $A\oplus C$.

## Bữa trưa tới hai lần

Đến trưa, cả ba hành lang đều sáng đèn. Oliver được giao viết địa chỉ. Bây giờ mỗi mẩu giấy có ba con số, một cho A, một cho B, một cho C. Trước khi viết, cậu đi kiểm tra căn phòng, rất cẩn thận. A và B chỉ gặp nhau ở ngọn đèn. A và C chỉ gặp nhau ở ngọn đèn, B và C cũng thế. Cậu rút ra kết luận:

"Không có hai hành lang nào chung nhau chỗ nào khác, nên chẳng thể nhầm được. Mỗi chỗ có đúng một địa chỉ."

Nghe rất hợp lý. Bạn hãy dừng lại đây một lát, thử tìm xem lập luận ấy hở ở chỗ nào.

Bác thợ nguội ngồi ở chỗ $(1;\ 1)$ gọi một bát súp. Bác nhận được hai. Cậu bé thứ nhất cầm mẩu giấy "1; 1; 0": một bước dọc A, một bước dọc B. Cậu bé thứ hai cầm mẩu giấy "0; 0; 1": một bước dọc C. Cậu nào cũng tin chắc là cậu kia đi lạc. Oliver tự mình đi theo cả hai mẩu giấy, và cả hai lần đều đứng trước cùng một bác thợ đang ngơ ngác.

::: {.verse}
**Một người, hai bát súp**

| Bác gọi một bát súp,
| Ngồi đợi giữa hầm sâu.
| Cậu đầu theo A, B,
| Bưng súp tới rất mau.
|
| Cậu sau theo lối C,
| Cũng bưng súp tới nơi.
| Hai tờ giấy đều đúng,
| Hai lối tới một người.
|
| Bác nhìn hai bát súp:
| "Tôi một miệng, một thìa!"
| Trách ai khi giấy đúng
| Cả tờ này, tờ kia?
:::

![Hình 2. Ba hành lang, cứ hai hành lang thì chỉ gặp nhau ở ngọn đèn. Vậy mà có hai mẩu giấy khác nhau cùng dẫn tới chỗ (1; 1).](figs/02-vi.svg)

Mà đâu chỉ có hai. Với chỗ $(3;\ 2)$, Alice tìm được "3; 2; 0", rồi "2; 1; 1", rồi "1; 0; 2", rồi "0; −1; 3". Đi thêm một bước dọc C thì bớt được một bước dọc A và một bước dọc B. Chỉ riêng một chỗ này đã có vô số mẩu giấy.

## Chuyến đi quay về chỗ cũ

Trục trặc nằm ở đâu? Alice đặt hai mẩu giấy của bác thợ cạnh nhau rồi trừ từng số một: $1-0$, $1-0$, $0-1$. Được mẩu giấy thứ ba: "1; 1; −1". Cô đi thử. Một bước dọc A, một bước dọc B, rồi lùi một bước dọc C, và cô lại đứng dưới ngọn đèn.

![Hình 3. Mẩu giấy 1; 1; −1 bắt ta đi trong cả ba hành lang, vậy mà cuối cùng lại về đúng ngọn đèn.](figs/03-vi.svg)

Mọi rắc rối đều do chuyến đi vòng nhỏ này mà ra. Cộng chuyến đi ấy vào mẩu giấy nào, ta cũng được mẩu giấy thứ hai cho cùng một chỗ: "3; 2; 0" cộng với "1; 1; −1" thành "4; 3; −1", và mẩu giấy ấy cũng dẫn tới $(3;\ 2)$. Ngược lại cũng đúng. Nếu một chỗ nào đó có hai mẩu giấy khác nhau, cứ lấy hai mẩu giấy trừ cho nhau, ta được một chuyến đi có bước chân hẳn hoi mà rốt cuộc lại về đèn. Bởi vậy không cần thử hết mọi chỗ trong phòng. Chỉ cần hỏi một câu ở chân đèn: có chuyến đi nào thật sự nhấc chân mà vẫn về đúng ngọn đèn không? Nếu chỉ có mỗi mẩu giấy "0; 0; 0" dừng ở đèn thì tổng là trực tiếp. Nếu còn mẩu giấy khác cũng dừng ở đó thì không.

Lỗ hổng trong lập luận của Oliver cũng lộ ra. Cậu đã so C với A, rồi so C với B. Nhưng A và B *cùng nhau* đi tới được cả mặt sàn, nên C nằm gọn trong phần ấy và chẳng đem thêm chỗ nào mới. So hành lang mới với từng hành lang cũ thì chưa đủ. Phải so với tất cả những chỗ mà các hành lang cũ hợp sức tới được.

## Ba đường dốc

Đến đây Oliver sẵn sàng tin rằng hễ có ba hành lang là thừa một. Bà Dunmirra dẫn cậu sang một cái giếng thang ở cạnh phòng. Trong giếng, mỗi chỗ có ba con số, số thứ ba là độ cao so với mặt sàn. Có ba đường dốc, tuy hai đường trong số đó lại nằm ngang: đường thứ nhất theo $(1;\ 0;\ 0)$, đường thứ hai theo $(1;\ 1;\ 0)$, đường thứ ba theo $(1;\ 1;\ 1)$. Ở đây địa chỉ có duy nhất không?

Hai bạn thử với chỗ $(2;\ 3;\ 5)$. Chỉ đường dốc thứ ba mới đi lên, nên phải đi đường ấy 5 lần. Lấy $(2;\ 3;\ 5)$ trừ $(5;\ 5;\ 5)$ còn $(-3;\ -2;\ 0)$. Trong hai đường còn lại, chỉ đường thứ hai làm đổi số thứ hai, nên phải đi đường ấy $-2$ lần. Bây giờ còn $(-1;\ 0;\ 0)$, tức là $-1$ lần đường thứ nhất:

$$(2;\ 3;\ 5)=(-1;\ 0;\ 0)+(-2;\ -2;\ 0)+(5;\ 5;\ 5)$$

Con số nào cũng là bắt buộc, và thử với chỗ khác thì cũng bắt buộc y như thế. Vậy là lần này Oliver nói đúng: mỗi chỗ có đúng một địa chỉ.

![Hình 4. Ba đường dốc trong không gian, nhìn chếch từ bên cạnh. Đi mỗi đường dốc một lần thì tới chỗ (3; 2; 1), và không mẩu giấy nào khác dẫn tới đó.](figs/04-vi.svg)

Cứ thắp đèn từng đường dốc một thì thấy được lý do. Đường thứ nhất cho ta một đường thẳng. Đường thứ hai đi ra ngoài đường thẳng ấy, và hai đường hợp sức tới được một mặt phẳng. Đường thứ ba lại đi ra ngoài mặt phẳng. Còn trên mặt sàn lúc trước, hành lang thứ ba không tới được chỗ nào mới.

![Hình 5. Lần lượt thắp đèn từng hành lang. Trong không gian, đường nào thêm vào cũng ra khỏi phần đã tới được. Trên mặt sàn, hành lang thứ ba thì không.](figs/05-vi.svg)

Với bao nhiêu không gian con cũng vậy: tổng là trực tiếp khi và chỉ khi mỗi không gian con thêm vào chỉ có chung vector $\mathbf 0$ với tổng của tất cả những không gian con đứng trước. Phải kiểm tra cả hai chiều. Giả sử hành lang mới và các hành lang trước cùng tới được một chỗ, không phải ngọn đèn. Chỗ ấy có ngay hai mẩu giấy, một tờ dùng hành lang mới, một tờ chỉ dùng các hành lang trước. Vậy tổng không trực tiếp. Bây giờ giả sử tổng không trực tiếp. Khi ấy có một chuyến đi thật sự nhấc chân mà vẫn về đèn. Hãy nhìn hành lang cuối cùng có bước chân. Đoạn đường ở đó phải được các hành lang trước bù lại cho hết. Vậy trên hành lang cuối cùng ấy có một chỗ, không phải ngọn đèn, mà các hành lang trước cũng tới được.

## Đếm cỡ phòng

Bà Dunmirra có cách nhanh hơn. Cửa trong Xưởng Tối không đề tên, chỉ đề một con số: cỡ của căn phòng phía sau. Con số ấy là **số chiều**. Hành lang có cỡ 1, mặt sàn có cỡ 2. Bà cộng cỡ của từng phần, rồi so với cỡ của nơi mà các phần ấy cùng nhau tới được.

| Các phần | Tổng các cỡ | Cỡ của nơi tới được | Trực tiếp? |
|---|---:|---:|---|
| A và B trên sàn | 1 + 1 = 2 | 2 | có |
| A, B và C trên sàn | 1 + 1 + 1 = 3 | 2 | không |
| Ba đường dốc | 1 + 1 + 1 = 3 | 3 | có |
| Mặt sàn và đường dốc thứ ba | 2 + 1 = 3 | 3 | có |
| Ba đường theo $(1;\ 0;\ 0)$, $(0;\ 1;\ 0)$, $(1;\ 1;\ 0)$ | 1 + 1 + 1 = 3 | 2 | không |

Hàng cuối là một cái bẫy. Giếng thang có cỡ 3, và ba cỡ cộng lại cũng bằng 3. Nhưng cả ba đường đều nằm trên mặt sàn, không tới được chỗ nào cao hơn. Phải so với nơi mà các phần *tới được*, chứ không phải với cả giếng.

Vì sao đếm như thế là đủ? Ở mỗi phần, ta chọn một cơ sở, tức là một bộ thanh cho mỗi chỗ trong phần ấy đúng một địa chỉ. Rồi bỏ tất cả các thanh vào chung một túi. Dùng các thanh trong túi thì tới được mọi nơi mà các phần tới được, và số thanh bằng tổng các cỡ. Nếu số thanh bằng đúng cỡ của nơi tới được thì không thanh nào thừa, và cả túi là một cơ sở (A1, Chương 5). Nếu nhiều thanh hơn thế thì có thể bỏ bớt một thanh, và khi ấy sẽ có chỗ mang hai địa chỉ. Cách đếm này chỉ dùng được khi các cỡ đều hữu hạn. Còn câu hỏi ở chân đèn thì dùng được cả cho những không gian vô hạn chiều.

## Ngăn kéo đựng địa chỉ

Cuối ngày, các mẩu giấy được cất vào một ngăn kéo. Có thể cộng hai mẩu giấy và kéo giãn một mẩu giấy theo từng con số, nên bản thân ngăn kéo cũng là một không gian. Không gian nào cũng cất chung được vào một ngăn kéo như thế, miễn là dùng cùng một loại số, chẳng hạn số thực. Các không gian ấy không cần nằm trong cùng một gian phòng. Từ mỗi không gian ta lấy một phần tử rồi xếp thành một bộ. Tất cả các bộ như thế làm thành một không gian mới, gọi là **tổng trực tiếp ngoài**. Cỡ của không gian này luôn bằng tổng các cỡ.

Còn việc đi theo mẩu giấy là một ánh xạ tuyến tính, từ ngăn kéo ra mặt sàn. Với A, B và C, ngăn kéo có cỡ 3 mà mặt sàn có cỡ 2. Ánh xạ từ cỡ 3 sang cỡ 2 thế nào cũng phải quên một hướng (Chương 2). Ở đây hướng bị quên là "1; 1; −1". Tổng là trực tiếp khi và chỉ khi chuyến đi không quên gì cả.

![Hình 6. Mỗi mẩu giấy dẫn tới một chỗ. Những mẩu giấy hơn kém nhau một bội của (1; 1; −1) thì dẫn tới cùng một chỗ.](figs/06-vi.svg)

Tất cả những chuyện này dùng làm gì? Nhờ tổng trực tiếp, ta cắt được một không gian lớn thành những phần nhỏ mà không mất gì: mỗi vector chỉ tách thành các phần theo một cách. Chính các cỗ máy chỉ cho ta chỗ cắt. Vector riêng là mũi tên mà cỗ máy chỉ kéo giãn, và hệ số kéo giãn gọi là trị riêng (A1, Chương 8). Giả sử $\mathbf u$, $\mathbf v$, $\mathbf w$ được kéo giãn với hệ số 1, 2 và 3, và $\mathbf u+\mathbf v+\mathbf w=\mathbf 0$ là một chuyến đi về tới đèn. Cho máy chạy một lần:

$$\mathbf u+2\mathbf v+3\mathbf w=\mathbf 0$$

Trừ đi đẳng thức đầu, còn $\mathbf v+2\mathbf w=\mathbf 0$. Cho máy chạy lần nữa: $2\mathbf v+6\mathbf w=\mathbf 0$. Trừ đi hai lần đẳng thức vừa rồi, còn $2\mathbf w=\mathbf 0$. Vậy $\mathbf w$ bằng $\mathbf 0$, kéo theo $\mathbf v$ bằng $\mathbf 0$, rồi $\mathbf u$ cũng thế. Muốn về đèn thì chỉ có cách đứng yên, và có bao nhiêu trị riêng khác nhau, miễn là hữu hạn, thì cũng trừ dần như thế được. Nếu các vector riêng hợp sức tới được cả không gian thì từ chúng ta có một cơ sở, và cỗ máy gọi là chéo hóa được.

## Con đường đã đi

![Hình 7. Tổng có trực tiếp không? Chỉ cần dùng một trong ba cách thử.](figs/07-vi.svg)

Bác thợ nguội ủ bát súp thứ hai trên một ống hơi nước, để dành ăn tối. Còn bà Dunmirra treo mấy câu này lên trên quầy viết địa chỉ:

::: {.verse}
**Dặn người viết địa chỉ**

| Hai đường chung ngọn đèn mờ,
| Nơi nào tới được, một tờ mà thôi.
| Thêm đường thì nhớ hỏi tôi:
| Nó ra khỏi chỗ cũ rồi hay chưa?
| Lại xem có chuyến đi thừa
| Nhấc chân mà vẫn đèn xưa đứng chờ.
| Có thì một chỗ hai tờ,
| Không thì đúng một, khỏi ngờ, cứ bưng.
:::

Alice vẫn cầm mẩu giấy của chỗ $(3;\ 2)$, tờ ghi "1 và 2". Cô gấp lại sao cho chỉ còn thấy số 1. Giữ một con số, bỏ con số kia đi, mẩu giấy vẫn dẫn tới một chỗ nào đó. Chỗ ấy ở đâu, và nếu gấp thêm một lần nữa thì sao?

## Bí mật toán học

> Cho $V_1,\dots,V_k$ là các không gian con của không gian vector $V$ trên trường $F$. **Tổng** $V_1+\dots+V_k$ là tập hợp mọi vector $\mathbf v_1+\dots+\mathbf v_k$ với $\mathbf v_j\in V_j$.
>
> Tổng ấy là **tổng trực tiếp**, viết là $V_1\oplus\dots\oplus V_k$, nếu mỗi vector của tổng chỉ có một cách tách như vậy. Các mệnh đề sau tương đương:
>
> 1. tổng là trực tiếp;
> 2. $\mathbf v_1+\dots+\mathbf v_k=\mathbf 0$ với $\mathbf v_j\in V_j$ chỉ xảy ra khi mọi $\mathbf v_j=\mathbf 0$;
> 3. $V_j\cap(V_1+\dots+V_{j-1})=\{\mathbf 0\}$ với $j=2,\dots,k$.
>
> Nếu các $V_j$ hữu hạn chiều thì hai mệnh đề sau cũng tương đương với chúng:
>
> 4. $\dim(V_1+\dots+V_k)=\dim V_1+\dots+\dim V_k$;
> 5. ghép các cơ sở của $V_1,\dots,V_k$ thành một danh sách thì được một cơ sở của tổng.
>
> **Tổng trực tiếp ngoài:** mọi bộ $(\mathbf v_1,\dots,\mathbf v_k)$ với $\mathbf v_j\in V_j$, cộng theo từng phần tử. Có thể lập tổng này cho mọi không gian vector trên cùng một trường $F$. Với các không gian con của $V$, ánh xạ $\sigma(\mathbf v_1,\dots,\mathbf v_k)=\mathbf v_1+\dots+\mathbf v_k$ là đơn ánh khi và chỉ khi tổng là trực tiếp.
>
> **Tổng các không gian riêng** của một toán tử, ứng với những trị riêng khác nhau, là tổng trực tiếp. Khi $V$ hữu hạn chiều, toán tử chéo hóa được khi và chỉ khi tổng ấy bằng cả $V$.

Dấu $\in$ đọc là "thuộc", dấu $\cap$ là phần chung. Tập $\{\mathbf 0\}$ chỉ có một phần tử là vector $\mathbf 0$, tức là ngọn đèn. Trường $F$ là tập các số được phép dùng, chẳng hạn các số thực. Đơn ánh là ánh xạ đưa hai phần tử khác nhau tới hai chỗ khác nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng các không gian con | Mọi chỗ tới được khi đi mỗi hành lang một đoạn | Cho biết nhiều phần hợp lại thì được gì |
| Tổng trực tiếp | Mỗi chỗ một mẩu giấy | Tách một vector thành các phần mà không mất gì |
| Thử ở vector $\mathbf 0$ | Muốn về đèn thì chỉ có cách đứng yên | Hỏi một câu thay cho vô số câu |
| Thử lần lượt từng phần | Đường dốc mới phải ra khỏi nơi các đường cũ tới được | Tìm ra phần bị thừa |
| Đếm | Cộng các số trên cửa thì bằng cỡ của nơi tới được | Cách thử nhanh nhất khi các cỡ hữu hạn |
| Tổng trực tiếp ngoài | Ngăn kéo đựng những mẩu giấy | Ghép không gian nhỏ thành không gian lớn |

## Thử nghĩ xem

1. Trong giếng thang, ai đó thắp đèn ba đường theo $(1;\ 0;\ 0)$, $(0;\ 1;\ 0)$ và $(1;\ 1;\ 0)$. Hãy tìm một chuyến đi có nhấc chân mà vẫn về đèn, và một địa chỉ thứ hai cho chỗ $(1;\ 1;\ 0)$.
2. Hai mặt phẳng đi qua đèn nằm trong giếng thang có cỡ 3. Tổng của chúng có thể là trực tiếp không? Hãy đếm.
3. Hai hành lang chạy theo $(3;\ 1)$ và $(1;\ 2)$. Mẩu giấy nào dẫn tới $(4;\ 3)$? Vì sao không có mẩu giấy thứ hai?

::: {.answers}
**Lời giải.** 1. Đi một bước đường thứ nhất, một bước đường thứ hai, lùi một bước đường thứ ba: $(1;\ 0;\ 0)+(0;\ 1;\ 0)-(1;\ 1;\ 0)=\mathbf 0$. Chỗ $(1;\ 1;\ 0)$ có hai mẩu giấy "0; 0; 1" và "1; 1; 0". 2. Không. Các cỡ cộng lại bằng $2+2=4$, còn nơi tới được nằm trong giếng thang nên có cỡ không quá 3. 3. Mẩu giấy "1 và 1", vì $(3;\ 1)+(1;\ 2)=(4;\ 3)$. Muốn đi về đèn thì $a(3;\ 1)+b(1;\ 2)=(0;\ 0)$, nên $a+2b=0$, tức là $a=-2b$. Khi ấy $3a+b=-5b$ cũng phải bằng 0, nên $b=0$ và $a=0$. Muốn về đèn chỉ có cách đứng yên.
:::

## Ghi chú lịch sử

**Thầy giáo và quá nhiều hướng.** Hermann Grassmann dạy học ở Stettin. Năm 1844 ông in cuốn sách về lý thuyết mở rộng, và năm 1862 in một bản viết lại. Trong công trình này đã có không gian con, sự độc lập, số chiều, cả tổng và phần chung của hai không gian con. Ông cũng thấy rằng chẳng có gì bắt ta dừng ở ba hướng. Trong không gian, ông viết, chỉ có ba hướng độc lập, nhưng trong lý thuyết thuần túy thì số hướng có thể tăng tới vô hạn. August Möbius không nhận ra giá trị của cuốn sách và từ chối viết bài điểm sách.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Hermann Günter Grassmann", MacTutor, Đại học St Andrews.*

**Nghề thứ hai.** Cuốn sách năm 1844 hầu như không ai để ý, và bản năm 1862 cũng chẳng khá hơn. Thất vọng, Grassmann lại quay về với tiếng Phạn và tiếng Goth. Nhờ công trình về ngôn ngữ, ông được bầu vào Hội Phương Đông Hoa Kỳ và được Đại học Tübingen trao bằng tiến sĩ danh dự. Phép đếm cỡ trong truyện này cũng là của ông: ông đã chứng minh rằng số chiều của tổng hai không gian con bằng tổng hai số chiều trừ đi số chiều của phần chung.

*Nguồn: như trên.*
