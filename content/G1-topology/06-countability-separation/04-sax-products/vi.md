---
title: Lá thư đến quá sớm
form: 2
quote: "Ông Pell không có nhà. Ông ấy còn chưa có ở đâu cả."
by: "Người vợ trẻ ở nhà số 5"
---

Lá thư đến đúng phố, đúng nhà, chỉ có điều sớm mất bốn mươi năm.

Thư gửi ông Barnaby Pell. Nhà số $5$ chưa ai nghe đến cái tên ấy. Nhà ấy có một đôi vợ chồng trẻ. Mãi đến lúc bác đưa thư đã bước xuống bậc thềm, người vợ mới quay sang bảo chồng: tên Barnaby nghe cũng hay đấy chứ.

::: {.verse}
**Gửi ông Pell**

| Thưa ông, đầu gối ra sao?
| Gầm giường ngó kỹ, ai nào thấy người.
| Thưa ông, còn thiếu tôi mười,
| Tháng sau xin trả, đừng cười rồi quên.
|
| Đúng đường, đúng cửa, đúng tên,
| Mỗi ông Pell ấy còn trên mây trời.
| Đưa thư ngước mắt: ông ơi,
| Thư ông đến trước ông rồi, nhận không?
:::

Vậy một địa chỉ ở Topolia không chỉ phải nói ở đâu, mà còn phải nói lúc nào. Trưởng bưu điện, ông Edmund, thở dài, kẻ thêm một đường thẳng nữa lên tấm bản đồ. Alice và Oliver giữ một thanh gỗ thẳng mà không ai được phép gọi là cây thước, còn giáo sư Abel giữ lọ mực.

## Thành phố của những cặp

Địa chỉ mới là một cặp $(x,y)$. Phần đầu $x$ là một ngôi nhà trong thành phố $X$, phần sau $y$ là một thời điểm trong thành phố $Y$ gồm mọi thời điểm. Tất cả các cặp ấy họp lại thành không gian **tích** $X\times Y$.

Thế bây giờ khu phố mở là gì? Trong một thành phố, khu mở là khu mà ai ở trong đó cũng nhích được một chút về mọi phía mà chưa ra khỏi khu. Lấy một khu mở $U$ gồm các ngôi nhà và một khu mở $V$ gồm các thời điểm. Mọi cặp có $x$ thuộc $U$ và $y$ thuộc $V$ làm thành một hình chữ nhật, viết là $U\times V$. Ông Edmund gọi nó là một con dấu, vì nó nói: "những nhà này, trong khoảng thời gian này". Một tập các cặp là mở nếu nó là hợp của những con dấu: quanh mỗi cặp của nó có một con dấu nằm trọn bên trong.

![Hình 1. Nhà xếp từ trái sang phải, thời gian đi từ dưới lên. Con dấu U × V chứa mọi cặp có nhà thuộc U và thời điểm thuộc V. Viền của nó là nét đứt, vì nó mở.](figs/01-vi.svg)

Ông Edmund đã vất vả nhiều vì chiếc thang của mình, trên đó $T_0$, $T_1$, Hausdorff, chính quy, chuẩn tắc xếp bậc nọ trên bậc kia. Giờ ông muốn biết những bậc nào còn giữ được sau khi bản đồ có thêm đường thẳng thứ hai.

## Khác một chỗ là đủ

Trước mặt mọi người là hai lá thư. Cả hai đều gửi đến nhà số $5$, một lá cho hôm nay, một lá cho bốn mươi năm nữa. Có hai khu mở quanh hai cặp ấy mà không gặp nhau không?

"Nhà thì như nhau," Oliver nói, "vậy cứ để yên các ngôi nhà. Thời điểm thì khác. Hãy tách hai thời điểm ra, rồi cho mỗi bên cả con phố."

Ai cũng chờ giáo sư chỉ ra chỗ sai. Chẳng có chỗ nào sai. Hai cặp khác nhau thì khác nhau ở ngôi nhà hoặc ở thời điểm, và khác một chỗ là đủ. Ở đây hai thời điểm $y_1$, $y_2$ có hai khu $V_1$, $V_2$ không gặp nhau. Vậy hai dải $X\times V_1$ và $X\times V_2$ cũng không gặp nhau. Tích của hai không gian Hausdorff là Hausdorff.

![Hình 2. Cùng một ngôi nhà ở hai thời điểm. Hai dải đều dài bằng cả con phố, và không gặp nhau vì các thời điểm của chúng không gặp nhau.](figs/02-vi.svg)

Cũng theo cách đó, $T_0$ và $T_1$ truyền từ hai thành phố sang tích của chúng. Với tính chính quy, ta đặt một con dấu nhỏ hơn vào trong con dấu lớn, trước là theo nhà, sau là theo thời điểm. Ngay cả địa chỉ có vô hạn phần cũng được, vì con dấu cho những địa chỉ như thế chỉ quy định hữu hạn phần, còn các phần khác thì để tự do.

Danh bạ chung cũng truyền được. Nếu các ngôi nhà có một cuốn với các trang $1,2,3$ và cứ thế, các thời điểm có một cuốn khác, thì những con dấu "trang $m$ với trang $n$" làm thành một cuốn danh bạ cho mọi cặp. Như thế có còn là một danh sách không? Còn: cứ đi theo từng đường chéo, cặp nào cũng có số thứ tự.

![Hình 3. Một danh sách cho mọi cặp trang. Trang 3 của cuốn này với trang 2 của cuốn kia mang số 8.](figs/03-vi.svg)

Oliver mừng quá, sơn luôn lên một tấm bảng dòng chữ "BẬC NÀO CŨNG QUA" rồi treo phía trên quầy.

## Bớt một người khỏi hàng

Một thành phố cũng có thể mất đi một phần. Khu mở của phần còn lại là khu mở cũ, bỏ đi những ai đã rời thành phố. Hai người trước đây có hai khu không gặp nhau thì nay vẫn có, chỉ là nhỏ hơn. Vì vậy $T_0$, $T_1$, Hausdorff, chính quy và cả hai loại danh sách đếm được đều truyền cho mọi phần.

Chuẩn tắc và Lindelöf thì kén hơn. Lấy hàng người dài vô tận ở truyện trước, cho thêm một ông cuối cùng đứng sau tất cả. Bây giờ hàng là compact, do đó Lindelöf. Có một ngọn đèn soi tới ông cuối, và soi luôn mọi người đứng sau một người nào đó. Hãy chọn ngọn đèn tiếp theo cho chính người ấy. Nó soi người ấy cùng mọi người trở lên đến một ai đó đứng gần đầu hàng hơn, rồi cứ thế. Trong một hàng sắp thứ tự tốt, không ai đi ngược lên đầu hàng mãi mà không hết đường, nên chỉ cần hữu hạn ngọn đèn. Rồi ông cuối cùng bỏ về nhà. Những người ở lại là một phần của hàng, và phần ấy không còn Lindelöf nữa. (Nó vẫn chuẩn tắc. Tính chuẩn tắc cũng có khi mất ở một phần, nhưng phải tìm trong một thành phố lạ hơn nơi này.) Nhưng phần ấy cũng không đóng, vì ông vừa về thuộc bao đóng của nó. Một phần **đóng** của không gian Lindelöf thì vẫn Lindelöf, và một phần đóng của không gian chuẩn tắc thì vẫn chuẩn tắc. Lý do là nhóm nào đóng trong một phần đóng thì cũng đóng trong cả thành phố, nên cứ lấy hàng rào của thành phố mà dùng.

Ông Edmund ghi "chỉ phần đóng" bên cạnh hai cái tên ấy. Tấm bảng của Oliver vẫn treo nguyên chỗ cũ.

## Hai chiếc đồng hồ

Trên nóc bưu điện có một chiếc đồng hồ chạy xuôi. Trong phòng Thư Thất Lạc có một chiếc chạy ngược, vì ở đó người ta tìm mọi thứ trong quá khứ. Giữa trưa, cả hai cùng chỉ $0$. Ba giờ sau, chiếc trên nóc chỉ $3$, còn chiếc kia chỉ $-3$. Mỗi chiếc đều làm việc theo khung giờ: khung $[a,b)$ gồm số nhỏ nhất là $a$ và mọi số lớn hơn $a$, nhỏ hơn $b$. Thành phố của các khung giờ là Lindelöf (truyện 6.1 đã xin bạn tin) và chuẩn tắc (truyện trước đã thấy).

Từ nay thư gửi đến phòng Thư Thất Lạc được cả hai đồng hồ đóng dấu. Con dấu gồm một khung giờ của chiếc trên nóc và một khung giờ của chiếc kia, tức là một hình vuông có cạnh dưới và cạnh trái, mà không có hai cạnh còn lại. Lá thư đến lúc $x$ nhận cặp $(x,-x)$. Tất cả các cặp ấy nằm trên một đường thẳng dốc xuống, gọi là $L$.

Lấy lá thư đến lúc $3$ và con dấu $[3;\ 4)\times[-3;\ -2)$. Còn lá thư nào khác hợp với con dấu này?

| Thư đến lúc | Đồng hồ trên nóc | Trong $[3;\ 4)$? | Đồng hồ kia | Trong $[-3;\ -2)$? |
|---:|---:|---|---:|---|
| $2{,}5$ | $2{,}5$ | không | $-2{,}5$ | có |
| $2{,}9$ | $2{,}9$ | không | $-2{,}9$ | có |
| $3$ | $3$ | **có** | $-3$ | **có** |
| $3{,}1$ | $3{,}1$ | có | $-3{,}1$ | không |
| $3{,}5$ | $3{,}5$ | có | $-3{,}5$ | không |

![Hình 4. Đường thẳng L gồm những cặp mà hai đồng hồ có thể cùng chỉ. Hình vuông của lúc 3 giờ chỉ gặp L ở đúng cái góc của nó. Thời điểm nào khác cũng vậy.](figs/04-vi.svg)

Không lá nào cả. Ai đến muộn hơn thì lại quá sớm trên đồng hồ thứ hai, ai đến sớm hơn thì quá sớm trên đồng hồ thứ nhất. Thời điểm nào cũng có một con dấu của riêng mình. Trên đường thẳng $L$, ai cũng sống như một ẩn sĩ, và ở đó có bao nhiêu số thực thì có bấy nhiêu ẩn sĩ.

Một đám đông như thế thì chia kiểu gì cũng được. Lấy một nhóm $A$ bất kỳ gồm các thời điểm. Ai không thuộc nhóm cũng có một con dấu không vướng người nào của $A$: cặp nằm ngoài đường thẳng thì nhích một chút vẫn còn ở ngoài đường thẳng, còn cặp nằm trên đường thẳng thì một mình một hình vuông. Vậy các cặp của $A$ làm thành một tập đóng trong thành phố của hai đồng hồ, các cặp của những thời điểm còn lại làm thành một tập đóng nữa, và hai tập không có điểm chung. Nếu thành phố này chuẩn tắc, thì mỗi cách chia các thời điểm thành hai nhóm đều phải có một hàng rào.

## Mỗi cách chia một tờ khai

Thế thì phải có bao nhiêu hàng rào? Ông Edmund bắt đầu thấy khó ở, còn giáo sư Abel cho mời những người đại diện vào.

Thành phố của hai đồng hồ có một danh sách đếm được những người đại diện: đó là các cặp gồm hai phân số. Con dấu nào cũng có một người ở trong. Giả sử nhóm $A$ nào cũng có hàng rào. Hãy chọn cho mỗi nhóm một hàng rào rồi giữ nguyên, với khu mở $U_A$ ở phía $A$ và khu mở $V_A$ ở phía còn lại. Khi ấy mỗi người đại diện $q$ có thể khai mình có ở trong $U_A$ hay không. Đi hết danh sách, ta được một tờ khai cho nhóm $A$: có, không, không, có, và cứ thế.

Hai nhóm khác nhau có thể có cùng một tờ khai không? Giả sử thời điểm $a$ thuộc $A$ mà không thuộc $B$. Khi ấy cặp của $a$ nằm trong $U_A$, và cũng nằm trong $V_B$. Phần chung của hai khu này là mở, nên chứa trọn một con dấu, và trong con dấu có một người đại diện $q$. Trên tờ khai của $A$ người ấy ghi "có", trên tờ khai của $B$ người ấy ghi "không".

![Hình 5. A là nhóm các thời điểm từ 0 đến 1, B là nhóm từ 0,5 đến 1,5. Hai dải màu là khu của hai nhóm, ai ở trong dải của nhóm nào thì ghi "có" cho nhóm ấy. Bên phải: thời điểm 0,25 thuộc A mà không thuộc B. Con dấu nhỏ của nó nằm trong dải của A và ở ngoài dải của B, và q₁ ở trong con dấu ấy.](figs/05-vi.svg)

| Người đại diện | Trên tờ khai của $A$ | Trên tờ khai của $B$ |
|---|---|---|
| $(0{,}3;\ -0{,}2)$ | có | **không** |
| $(0{,}8;\ -0{,}7)$ | có | có |
| $(1{,}3;\ -1{,}2)$ | không | có |
| $(2{,}3;\ -2{,}2)$ | không | không |

Vậy số tờ khai ít nhất phải bằng số nhóm. Nhưng cứ ghi $1$ thay cho "có", $0$ thay cho "không", viết liền nhau sau dấu phẩy, thì mỗi tờ khai thành một số thực. Có bao nhiêu số thực thì chỉ có bấy nhiêu tờ khai, tức là bằng số thời điểm. Mà số nhóm lại nhiều hơn số thời điểm. Mới ba thời điểm đã có tám nhóm. Có vô hạn thời điểm thì cũng không khá hơn. Thật vậy, giả sử nhóm nào cũng đặt được tên theo một thời điểm. Hãy lập nhóm gồm mọi thời điểm không thuộc nhóm mang tên mình. Nhóm này mang tên thời điểm nào? Nếu thời điểm ấy thuộc nhóm thì nó không thuộc, còn nếu không thuộc thì nó lại thuộc.

Không đủ tờ khai. Ở đâu đó có một cách chia các thời điểm mà chẳng có hàng rào nào, và đó không phải lỗi của người dựng rào.

Alice hỏi đó là cách chia nào. Các tờ khai không nói, giáo sư đáp, chúng chỉ cho biết là có một cách như thế.

Đó là **bổ đề Jones**: trong một không gian khả ly và chuẩn tắc, không tập đóng nào gồm toàn ẩn sĩ mà đông bằng các số thực.

Vậy thành phố của hai đồng hồ là chính quy mà không chuẩn tắc. Nó cũng không thể là Lindelöf, vì nếu thế thì hai ông đốc công với cây kéo đã rào xong rồi. Hai thành phố đều chuẩn tắc và Lindelöf mà tích của chúng vẫn có thể chẳng được cái nào. Oliver gỡ tấm bảng xuống, lật ra mặt sau và viết: "ĐẾN CHÍNH QUY THÔI".

## Con đường đã đi

![Hình 6. Con đường của truyện này. Sau con dấu là hai chặng có thứ truyền được sang tích, rồi đến ba chặng có thứ bị mất.](figs/06-vi.svg)

| Tính chất | Một phần của thành phố | Tích của hai thành phố |
|---|---|---|
| $T_0$, $T_1$, Hausdorff, chính quy | truyền cho mọi phần | truyền được |
| Thỏa tiên đề đếm được thứ nhất, thứ hai | truyền cho mọi phần | truyền được |
| Khả ly | không phải lúc nào cũng được: đường thẳng $L$ cũng là một phần | truyền được |
| Lindelöf | truyền cho phần đóng | **không phải lúc nào cũng được**: hai đồng hồ |
| Chuẩn tắc | truyền cho phần đóng | **không phải lúc nào cũng được**: hai đồng hồ |

Còn một nơi nữa cùng loại, ở ven biển. Trên mặt nước, các khu mở vẫn như bạn đã quen. Còn nhà trên bờ thì khu mở là những mặt hồ tròn chỉ chạm bờ đúng trước cửa nhà ấy, mỗi hồ tính thêm chính ngôi nhà. Không hồ nào tới được cửa nhà bên cạnh, nên cả bờ biển là một hàng ẩn sĩ và là một tập đóng. Các cặp gồm hai phân số ở trên mặt nước là một danh sách đếm được những người đại diện. Vậy theo bổ đề Jones, nơi này cũng không chuẩn tắc. Người ta gọi nó là **mặt phẳng Moore**.

![Hình 7. Mặt phẳng Moore. Nhà trên bờ có những mặt hồ chỉ chạm bờ ở đúng cửa nhà. Điểm ở trên mặt nước có những hình tròn nhỏ quanh nó.](figs/07-vi.svg)

::: {.verse}
**Hai chiếc đồng hồ**

| Chiếc xuôi, chiếc ngược đường nhau,
| Chiếc nào riêng lẻ cũng mau dựng rào.
| Ghép đôi, đóng dấu giờ vào,
| Ngó quanh chẳng gặp người nào sánh vai.
|
| Chia phe đủ kiểu, chia hoài,
| Kiểu nhiều hơn hẳn tờ khai ở đây.
| Thế nên có một cuộc này
| Hai phe đứng đó, chẳng dây rào nào.
:::

Lá thư của ông Pell được cất vào một ngăn kéo có con dấu riêng, dịch sang bốn mươi năm sau. Đến lúc này ông Edmund đã có cả một kệ đầy những thành phố trục trặc chỗ nọ chỗ kia, và có người ghé vào chỉ để ngắm chúng. Ông bắt đầu nghĩ đến chuyện bán vé. Nhưng xem một bộ sưu tập toàn những thất bại thì học được điều gì?

## Bí mật toán học

> **Định lý.** 1. Các tính chất $T_0$, $T_1$, Hausdorff, chính quy, thỏa tiên đề đếm được thứ nhất và thứ hai truyền cho mọi không gian con. Chuẩn tắc và Lindelöf truyền cho mọi không gian con đóng.
>
> 2. Các tính chất $T_0$, $T_1$, Hausdorff và chính quy truyền cho mọi tích. Thỏa tiên đề đếm được thứ nhất, thứ hai và khả ly truyền cho tích đếm được các không gian.
>
> **Định lý (bổ đề Jones).** Cho $X$ khả ly và chuẩn tắc, $D\subseteq X$ đóng và rời rạc. Khi ấy số tập con của $D$ không vượt quá số các số thực (lực lượng continuum). Do đó $D$ có ít điểm hơn số các số thực.
>
> **Định lý.** Tích của hai bản sao của đường thẳng các khung giờ là khả ly và chính quy, nhưng không chuẩn tắc và không Lindelöf. Mặt phẳng Moore cũng vậy.

Cách đọc các ký hiệu: $X\times Y$ là tập mọi cặp $(x,y)$ với $x$ thuộc $X$ và $y$ thuộc $Y$. Không gian con $D$ là rời rạc nếu mỗi điểm của nó có một tập mở của $X$ không chứa điểm nào khác của $D$. Trong truyện, đó là những ẩn sĩ. Các sách khác gọi đường thẳng các khung giờ là đường thẳng Sorgenfrey, và tích của nó với chính nó là mặt phẳng Sorgenfrey.

Đường thẳng $L$ đóng trong mặt phẳng thông thường, mà thành phố của hai đồng hồ có mọi tập mở của mặt phẳng thông thường và còn nhiều hơn. Vì vậy ở đó $L$ vẫn đóng. Bổ đề không chỉ đích danh cách chia nào thất bại. Nó chỉ đếm, và thấy rằng không thể cách nào cũng thành công.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian tích | Một con dấu: những nhà này, trong khoảng thời gian này | Ghép hai không gian làm một |
| Hausdorff truyền sang tích | Hai dải dài bằng cả con phố | Khác nhau một tọa độ là đủ |
| Danh sách đếm được truyền sang tích | Đếm các cặp theo đường chéo | Có một cuốn danh bạ cho mọi cặp |
| Phần đóng | Ông cuối hàng bỏ về | Biết khi nào giữ được chuẩn tắc và Lindelöf |
| Hai chiếc đồng hồ | Hình vuông chỉ gặp $L$ ở một góc | Có một không gian chính quy mà không chuẩn tắc |
| Bổ đề Jones | Mỗi cách chia một tờ khai có, không | Chỉ ra rằng thiếu một hàng rào |

## Thử nghĩ xem

1. Giả sử cả hai đồng hồ đều chạy xuôi, nên lá thư đến lúc $x$ nhận cặp $(x,x)$. Mỗi thời điểm có còn một mình trong một con dấu nào đó không?
2. Trong mặt phẳng Moore, chỉ có các nhà số $1,2,3,\ldots$ trên bờ cãi nhau, bên chẵn với bên lẻ. Bổ đề Jones có cấm dựng hàng rào không? Bạn dựng được không?
3. Thành phố của hai đồng hồ là khả ly. Vì sao đường thẳng $L$ của nó lại không khả ly?

::: {.answers}
**Lời giải.** 1. Không. Con dấu nào quanh $(3;\ 3)$ cũng chứa một hình vuông $[3,b)\times[3,b)$, và mọi thời điểm sau $3$, trước $b$ đều nằm trong đó. Bây giờ cùng một thời điểm thì hợp cả hai khung giờ. 2. Bổ đề không cấm gì, vì nó chỉ nói về những tập đông bằng các số thực. Và có hàng rào: cho mỗi nhà một mặt hồ bán kính $\frac14$. Hai tâm bất kỳ cách nhau ít nhất $1$, nên không hai hồ nào gặp nhau. 3. Trên $L$, một mình mỗi cặp đã là một tập mở. Danh sách người đại diện sẽ phải ghi hết mọi cặp của $L$, mà không danh sách nào ghi hết được chừng ấy thời điểm.
:::

## Ghi chú lịch sử

**Ngành luật mất một người.** Floyd Burton Jones lớn lên ở Texas và muốn làm luật sư, nhưng ông nhận ra mình không học thuộc lòng được nhiều. Ông chuyển sang hóa học, phải học thêm toán cho ngành ấy, rồi ở lại luôn với toán. Bài báo năm 1937 của ông về các không gian chuẩn tắc có bổ đề đếm các tờ khai. Về sau ông nổi tiếng là một người thầy. Ông thích đưa cho sinh viên những mệnh đề sai như thể chúng đúng rồi bảo chứng minh, và khuyên họ cứ sửa định lý cho đến khi chứng minh được. Tấm bảng của Oliver sẽ là một bài tập tốt cho lớp của ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Floyd Burton Jones", MacTutor History of Mathematics; Math 3.0 Handbook, G1, ghi chú của chương 6.*

**Hai trang báo.** Hai chiếc đồng hồ đến từ một bài ngắn năm 1947 của Robert Sorgenfrey, in ở trang 631 và 632 của một tạp chí Mỹ. Jean Dieudonné đã hỏi: có một tính chất nằm giữa compact và chuẩn tắc, liệu nó có truyền từ hai không gian sang tích của chúng không? Sorgenfrey lấy đường thẳng với các khung giờ $[a,b)$, nhân nó với chính nó, và câu trả lời là không. Đến nay, bộ *Encyclopedia of Mathematics* vẫn giới thiệu đường thẳng của ông như một phản ví dụ cho nhiều tính chất. Thì ra người ta cũng nổi tiếng được nhờ một thành phố làm hỏng việc.

*Nguồn: Math 3.0 Handbook, G1, ghi chú của chương 6; Encyclopedia of Mathematics, "Sorgenfrey topology".*
