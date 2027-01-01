---
title: Hai lớp màn
form: 2
quote: "Cấm nhìn hai mặt số nhỏ. Ai lỡ nhìn rồi thì nước uống chữa nấc để ở bên trái."
by: "Giấy dán trên ấm nước lớn, chữ của bà Gessolk"
---

Tấm màn dày đem đi giặt, lúc nhận về chỉ còn bằng chiếc khăn tay.

Sáng thứ năm, bà Gessolk đốt lò giơ nó lên trước đèn xem một hồi rồi nhét vào túi tạp dề. Trước đó nó treo trước ấm nước lớn, và treo ở đấy là có việc. Ấm có ba mặt số. Hai mặt số đầu gắn trên hai ống nhỏ, kim của chúng giật liên hồi từ sáng tới tối. Mặt số thứ ba gắn ngay trên ấm, đứng yên, và đó mới là con số mà người ở chỗ thang máy cần hỏi. Ai nhìn kim giật quá một phút là bị nấc. Oliver đã nhìn suốt mười phút, vì cậu muốn biết chuyện ấy có thật không, và chuyện ấy có thật.

Trong rương còn hai tấm màn mỏng, mỗi tấm vừa đủ che một ống. Bà Gessolk treo tấm thứ nhất trước ống thứ nhất. Cái kim thứ hai vẫn giật, và Oliver vẫn nấc.

Hai tấm màn mỏng, treo lần lượt, có làm được việc của tấm màn dày không? Và về sau có ai nhìn ra được là việc ấy đã làm qua hai bước không?

## Ba số, hai số, một số

Ba mặt số cho ta một bộ ba số $(x,y,z)$, và tất cả các bộ ba làm thành không gian $V=\mathbb R^3$. Cô bé Alice ghi lại ba mặt số ba lần, bên cạnh là những gì còn thấy được khi có màn.

| Lần ghi | Không che | Màn thứ nhất | Cả hai màn |
|---|---|---|---|
| 1 | $(5,4,7)$ | $(4,7)$ | $7$ |
| 2 | $(2,4,7)$ | $(4,7)$ | $7$ |
| 3 | $(9,1,7)$ | $(1,7)$ | $7$ |

![Hình 1. Các mặt số trong ba lần ghi. Mảnh vải xám là một tấm màn. Có đủ hai màn thì không còn gì giật nữa.](figs/01-vi.svg)

Từ lần ghi 1 sang lần ghi 2 chỉ có kim thứ nhất chạy, và treo một tấm màn là không ai hay biết. Đến lần ghi 3 thì kim thứ hai cũng đã chạy, nên phải có tấm màn thứ hai. Treo đủ hai tấm, người ta thấy 7, rồi 7, rồi lại 7. Tấm màn dày ngày trước cũng cho thấy đúng như thế. Oliver ngồi nhìn thêm mười phút nữa và khỏi nấc.

Ta nói lại chuyện này theo cách đã học hôm thứ ba. Mọi thay đổi của riêng mặt số thứ nhất là các vector $(a,0,0)$. Chúng làm thành một đường thẳng, ta gọi là $U$. Tấm màn thứ nhất để lại không gian thương $V/U$: hai bộ ba được coi là một nếu hiệu của chúng thuộc $U$. Lớp kề của $(5,4,7)$ gồm mọi bộ ba có hai số sau là $4,7$, nên $(4,7)$ là một cái tên hợp lý cho nó. Số chiều là $3-1=2$.

Tấm màn dày che mọi thay đổi $(a,b,0)$ của hai mặt số đầu. Chúng làm thành một mặt phẳng $W$, và đường thẳng $U$ nằm trong đó. Không gian thương $V/W$ có số chiều $3-2=1$, mỗi lớp kề mang tên một con số, ở đây là 7.

## Tấm màn thứ hai che mất điều gì?

Tấm màn mỏng thứ hai không treo trước ba mặt số để trần. Nó treo trước những gì tấm thứ nhất còn để lại. Vậy nó phải che mất một hướng của $V/U$, và ta cần nói rõ đó là hướng nào.

Nó che mất các thay đổi của mặt số thứ hai, nhìn qua tấm màn thứ nhất. Đó là các lớp kề $(0,b,0)+U$. Lấy mọi vector $(a,b,0)$ của $W$ ta cũng được đúng những lớp kề ấy, vì đằng nào số $a$ cũng bị che. Bởi vậy ta viết chúng là $W/U$: phần còn lại của $W$ khi đã bỏ qua $U$. Đó là một đường thẳng trong $V/U$, vì $2-1=1$.

Sau cả hai màn, ta có không gian thương $V/U$, và trong đó ta lại hẹn nhau bỏ qua $W/U$. Viết bằng ký hiệu thì đó là $(V/U)/(W/U)$. Phần tử của nó là lớp kề của những lớp kề. Chẳng hạn lớp kề của $(4,7)$ gồm $(4,7)$, $(1,7)$ và mọi cặp số khác có số sau là 7, mà mỗi cặp ấy lại là tên của cả một đường thẳng gồm các bộ ba. Để gọi tên lớp kề gồm tất cả các cặp ấy, chỉ cần một con số 7. Điều ta muốn khẳng định là:

$$(V/U)/(W/U)\cong V/W$$

Trông cứ như ai đó đã giản ước $U$ trong một phân số. Nhưng đây không phải phân số, nên phải có lý do đàng hoàng. Lý do nằm ở định lý hôm thứ tư: lấy không gian xuất phát của một ánh xạ tuyến tính, chia cho phần bị nó quên, ta được một bản sao của phần nó đạt tới. Vậy ta tìm một ánh xạ từ $V/U$ lên $V/W$ quên đúng $W/U$. Ta thử

$$v+U\;\mapsto\;v+W.$$

Mũi tên đọc là "đi tới". Ở chiếc ấm, $(4,7)$ đi tới $7$. Quy tắc này dùng một bộ ba $v$ của lớp kề, nên hãy để hai người cùng thử. Alice lấy $(5,4,7)$, Oliver lấy $(2,4,7)$. Hiệu $(3,0,0)$ thuộc $U$, mà $U$ là một phần của $W$. Thế nên cả hai tới cùng một lớp kề của $W$. Với hai bộ ba bất kỳ của cùng một lớp kề, chuyện cũng y như vậy. Quy tắc còn tuyến tính nữa, vì muốn cộng các lớp kề thì ta cộng phần tử của chúng.

Nó quên gì? Lớp kề $v+W$ là vector 0 của $V/W$ khi và chỉ khi $v$ thuộc $W$, vậy hạt nhân là $W/U$. Nó đạt tới đâu? Tới tất cả, vì lớp kề nào của $W$ cũng có một $v$ trong đó. Định lý hôm thứ tư chỉ đòi hỏi có thế. Kết quả là **định lý đẳng cấu thứ ba**: nếu $U$ nằm trong $W$ thì quên $U$ trước, rồi quên nốt phần còn lại của $W$, ta được một bản sao của $V/W$. Số thứ tự là do sách vở đặt sẵn. Định lý thứ ba chỉ cần hai tấm màn của ta, nên ta gặp nó trước định lý thứ hai.

![Hình 2. Hai con đường từ ba mặt số tới một con số. Đường phía trên đi qua V/U và có hai bước, đường phía dưới có một bước, và cả hai tới cùng một chỗ.](figs/02-vi.svg)

::: {.verse}
**Hai tấm màn mỏng**

| Màn đầu che một chiếc kim,
| Màn sau che nốt, lặng im cả hai.
| Thay bằng một tấm màn dày,
| Còn nguyên số bảy đứng ngay chỗ này.
:::

## Khi nào thì hỏng?

Oliver, nay đã nói được cho ra câu, hỏi có bỏ được mấy chữ "nếu $U$ nằm trong $W$" không. Vậy cứ để tấm màn thứ nhất che mặt số 1 như trước, còn $W$ là các thay đổi của riêng mặt số 2, tức $(0,b,0)$. Lần này $U$ không nằm trong $W$. Không gian thương $V/W$ giữ lại mặt số 1 và mặt số 3. Ở đó, lần ghi 1 và lần ghi 2 mang tên $(5,7)$ và $(2,7)$. Nhưng sau tấm màn thứ nhất, cả hai đều là $(4,7)$. Người chỉ thấy $(4,7)$ không thể biết phải đổi nó thành $(5,7)$ hay $(2,7)$. Không có ánh xạ nào từ $V/U$ tới $V/W$ theo quy tắc này.

## Cái cân sai hai kiểu

Có khi nào người ta cố ý quên qua hai bước không? Than đưa xuống được cân mỗi giờ một lần, và số cân đúng của bốn giờ là $3,4,6,9$. Nhưng có người để quên một cái xô trên bàn cân, nên cân chỉ dư 2. Hôm khác, lò xo lại mỏi, cứ qua một giờ, kim lại chỉ dư thêm 1. Khi ấy các chỗ dư là $2,3,4,5$.

| Cân chỉ | Mức tăng | Mức tăng của mức tăng |
|---|---|---|
| Cân đúng: $3,4,6,9$ | $1,2,3$ | $1,1$ |
| Có cái xô: $5,6,8,11$ | $1,2,3$ | $1,1$ |
| Cái xô và lò xo: $5,7,10,14$ | $2,3,4$ | $1,1$ |

Ở đây $V$ là không gian các dãy bốn số. Các dãy $(c,c,c,c)$ làm thành $U$. Các dãy mỗi giờ thay đổi cùng một lượng làm thành $W$, và $U$ nằm trong $W$, vì lượng ấy có thể là 0. Ai chỉ ghi mức tăng là đã quên $U$, và cái xô biến mất. Ai lấy mức tăng của mức tăng, mà sách gọi là sai phân cấp hai, là đã quên $W$, và cả cái sai do lò xo mỏi cũng biến mất. Số chiều là 4, rồi 3, rồi 2.

![Hình 3. Ba hàng của bảng, vẽ thành ba đường chấm. Cái xô đẩy cả đường lên cao, lò xo mỏi làm nó nghiêng đi. Độ cong của nó thì giữ nguyên.](figs/03-vi.svg)

Người ta xử lý các bản ghi dài về nhiệt độ hay giá cả theo cách này, khi không tin vào số 0 của dụng cụ hoặc ngại nó cứ lệch dần. Nhưng nếu bản thân lượng than mỗi giờ tăng thêm một lượng như nhau thì điều này cũng bị quên cùng với cái sai.

## Cuốn sách nhìn dọc theo gáy

Sau tấm màn thứ nhất, ta còn nói được gì về $V$? Cuốn sổ than của bà Gessolk cho ta một hình ảnh. Dựng nó đứng lên, mở xòe ra, rồi nhìn từ trên xuống, dọc theo gáy. Ở đây số thứ nhất, $x$, chỉ hướng lên trên, dọc theo gáy. Đó là hướng ta không nhìn thấy, chính là $U$. Nhìn từ trên, gáy chỉ còn một điểm, và mỗi tờ giấy là một đường thẳng qua điểm ấy.

![Hình 4. Bên trái là ba tờ giấy trong không gian, có gáy sách U nằm theo hướng x. Bên phải cũng là ba tờ ấy nhìn từ trên, chỉ còn y và z. Mỗi tờ đã thành một đường thẳng qua 0.](figs/04-vi.svg)

Nói "tờ giấy", ta muốn nói cả một mặt phẳng chứa gáy sách, không có mép. Chẳng hạn tờ $y=z$ chứa $(5,4,4)$, và nhìn từ trên thì đó là $(4,4)$ trên đường thẳng $y=z$.

| Trong $V$, có chứa gáy sách | Trong $V/U$ |
|---|---|
| Riêng gáy sách $U$ | Điểm $0$ |
| Tờ $y=z$ | Đường thẳng $y=z$ |
| Tờ $z=0$, tức $W$ của ta | Đường thẳng $z=0$, tức $W/U$ |
| Cả $V$ | Cả $V/U$ |

Mỗi đường thẳng qua 0 ở cột bên phải là hình của đúng một tờ giấy. Muốn tìm tờ ấy, ta gom mọi vector mà nhìn từ trên thì thấy nằm trên đường thẳng đó. Hai vector nhìn thấy trên đường thẳng thì tổng và bội của chúng cũng nhìn thấy trên đó. Vậy chúng làm thành một không gian con, và gáy sách thuộc về nó, vì ta nhìn thấy gáy ở điểm $0$. Mặt khác, một tờ giấy chứa gáy mà đã chứa một vector thì chứa luôn mọi thứ nằm trên và dưới vector ấy theo hướng của gáy. Vậy nó chứa mọi vector nhìn thấy trên đường thẳng của nó, và hai tờ cho cùng một đường thẳng thì chỉ là một tờ. Lập luận này không hề hỏi đến số chiều. Với mọi $V$ và $U$, các không gian con của $V/U$ ứng từng cái một với các không gian con của $V$ chứa $U$. Đó là **định lý tương ứng**. Nhờ nó, muốn tìm các không gian con của một không gian thương, ta có thể tìm ngay trong $V$.

Mặt phẳng nào không chứa gáy thì không nhận ra được nữa. Hai mặt phẳng $x=0$ và $x=y+z$ khác nhau, nhưng nhìn từ trên thì mặt nào cũng phủ kín tất cả.

## Con dốc trong hơi nước

Từ đầu đến giờ, không gian con này nằm trong không gian con kia. Khi không cái nào chứa cái nào, ta cần đến định lý thứ hai. Từ sàn gian lò có một con dốc đi lên, để đẩy xe than. Ở đây các chữ cũ mang nghĩa mới. Một chỗ là $(x,y,z)$, và bây giờ $z$ là độ cao. Con dốc là mặt phẳng $U$ gồm mọi chỗ có $z=x$, còn sàn là mặt phẳng $W$ gồm mọi chỗ có $z=0$. Hơi nước nằm thành từng tầng ngang, và nhìn qua nó người ta chỉ biết ai đang đứng cao bao nhiêu. Như vậy người ta nhìn thấy các lớp kề của $W$, mỗi độ cao một lớp.

Oliver định chia con dốc cho cái sàn và viết $U/W$. Viết thế không có nghĩa, vì sàn không phải là một phần của dốc. Những bước đi nào trên dốc bị hơi nước che mất? Những bước vừa nằm trên dốc vừa giữ nguyên độ cao, tức là thuộc cả hai mặt phẳng. Chúng làm thành **giao** $U\cap W$. Ở đây đó là các vector $(0,y,0)$, đi ngang qua mặt dốc. Hai chỗ $(2,1,2)$ và $(2,5,2)$ có hiệu là $(0,4,0)$, và cả hai đều ở độ cao 2.

![Hình 5. Con dốc U đi lên từ sàn W. Mỗi tầng hơi nước là một lớp kề của W, và gặp con dốc theo một đường ngang.](figs/05-vi.svg)

Ta lại làm như hôm thứ tư. Ánh xạ đưa một chỗ $u$ trên dốc tới tầng $u+W$ của nó. Hạt nhân là $U\cap W$. Nó đạt tới các tầng $u+W$, và mọi chỗ trong những tầng ấy đều là tổng $u+w$. Tập hợp các tổng này được gọi là $U+W$. Vậy ảnh là $(U+W)/W$, và ta được **định lý đẳng cấu thứ hai**:

$$U/(U\cap W)\cong(U+W)/W$$

Nói bằng lời: mỗi đường ngang trên dốc ứng với một tầng mà con dốc đi tới. Số chiều bên trái là $2-1$, bên phải là $3-2$.

Vì sao là $U+W$ mà không phải cả $V$? Thay con dốc bằng một vạch phấn trên sàn, gồm mọi $(x,0,0)$. Vạch phấn nằm trong $W$, nên $U\cap W=U$ và vế trái chỉ còn vector 0. Vạch phấn chỉ tới được một tầng, là chính cái sàn. Khi ấy $U+W=W$, và vế phải cũng chỉ có vector 0. Trong khi đó $V/W$ vẫn có đủ mỗi độ cao một tầng.

Nếu các số chiều hữu hạn, định lý cho $\dim U-\dim(U\cap W)=\dim(U+W)-\dim W$. Đó là quy tắc tính số chiều của một tổng ở Chương 5 của cuốn sách đầu tiên, và giờ ta còn thấy quy tắc ấy đếm những lớp kề nào.

## Ba định lý, một cách làm

Alice kẻ một cái bảng, và bà Gessolk đóng nó lên đúng chỗ trước đây dán tờ giấy về bệnh nấc.

| Định lý | Ánh xạ | Quên | Đạt tới |
|---|---|---|---|
| Thứ nhất | $v\mapsto T(v)$ | $\ker T$ | $\operatorname{im}T$ |
| Thứ hai | $u\mapsto u+W$, với $u$ thuộc $U$ | $U\cap W$ | $(U+W)/W$ |
| Thứ ba | $v+U\mapsto v+W$ | $W/U$ | $V/W$ |

Lần nào cách làm cũng như nhau. Ta tìm một ánh xạ, hỏi nó quên gì và đạt tới đâu, phần còn lại đã có định lý thứ nhất lo.

## Con đường đã đi

![Hình 6. Từ hai tấm màn mỏng đến một cách làm chung.](figs/06-vi.svg)

Đến tối, bà Gessolk bỗng hắt hơi. Bà rút chiếc khăn tay trong túi tạp dề ra, và ba chiếc chìa khóa rơi xuống sàn. Cả ba là của cùng một cánh cửa, bà bảo. Sau cửa là một gian kho không có điểm cuối.

Một thứ vô tận lớn chừng nào, nếu ta chỉ nói được nó còn thiếu những gì?

## Bí mật toán học

> **Định lý đẳng cấu thứ ba.** Cho $U\subseteq W$ là các không gian con của $V$. Khi đó $W/U$ là không gian con của $V/U$, và $(V/U)/(W/U)\cong V/W$.
>
> **Định lý đẳng cấu thứ hai.** Cho $U$ và $W$ là hai không gian con bất kỳ của $V$. Khi đó $U/(U\cap W)\cong(U+W)/W$.
>
> **Định lý tương ứng.** Cho $U$ là không gian con của $V$. Mỗi không gian con của $V/U$ có dạng $W/U$, với đúng một không gian con $W$ của $V$ chứa $U$.

Dấu $U\subseteq W$ nghĩa là mọi vector của $U$ đều thuộc $W$, kể cả khi $U=W$. $U\cap W$ gồm các vector thuộc cả hai, còn $U+W$ gồm mọi tổng $u+w$. Ba khẳng định đúng trên mọi trường và không cần số chiều hữu hạn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $W/U$ | Mặt số 2, nhìn qua tấm màn thứ nhất | Gọi tên phần mà bước thứ hai quên |
| $(V/U)/(W/U)\cong V/W$ | Hai màn mỏng, một màn dày | Quên từng bước một |
| $U\subseteq W$ | $(4,7)$ không biết gì về số 5 | Biết khi nào hai bước gộp được làm một |
| Mức tăng của mức tăng | Cái xô và lò xo mỏi | Bỏ cái sai ra khỏi bản ghi |
| Định lý tương ứng | Cuốn sách nhìn dọc theo gáy | Tìm các không gian con của không gian thương |
| $U/(U\cap W)\cong(U+W)/W$ | Con dốc trong hơi nước | So sánh hai không gian con |
| Một cách làm | Ánh xạ, hạt nhân, ảnh | Tự tìm lại các định lý như thế |

## Thử nghĩ xem

1. Trong $\mathbb R^4$ cho $U$ gồm mọi $(a,b,0,0)$ và $W$ gồm mọi $(0,b,c,0)$. Tìm $U\cap W$ và $U+W$, rồi tính số chiều hai vế của định lý thứ hai.
2. Cho $W$ là một mặt phẳng qua $0$ trong $\mathbb R^3$. $\mathbb R^3/W$ có những không gian con nào, và chúng ứng với những không gian con nào của $\mathbb R^3$?
3. Lấy mức tăng của dãy $3,4,6,9$ ba lần liền. Còn lại gì, không gian mọi kết quả có thể có mấy chiều, và không gian các dãy bị quên có mấy chiều?

::: {.answers}
**Lời giải.** 1. $U\cap W$ gồm mọi $(0,b,0,0)$, số chiều bằng 1. $U+W$ gồm mọi $(a,b,c,0)$, số chiều bằng 3. Vế trái có $2-1=1$, vế phải có $3-2=1$. 2. $\mathbb R^3/W$ có số chiều $3-2=1$. Đó là một đường thẳng, nên không gian con của nó chỉ có $\{0\}$ và chính nó. Ứng với $\{0\}$ là $W$, ứng với cả đường thẳng là $\mathbb R^3$. Giữa một mặt phẳng và cả không gian không còn gì khác. 3. Mức tăng lần đầu là $1,2,3$, rồi $1,1$, rồi $0$. Mỗi kết quả là một con số, và số nào cũng có thể gặp, chẳng hạn từ dãy $0,0,0,c$, nên số chiều là 1. Vì $4-3=1$, các dãy bị quên làm thành một không gian 3 chiều.
:::

## Ghi chú lịch sử

**Một cái tên che một cái tên.** Ở Göttingen, suốt nhiều năm Emmy Noether không được phép dạy dưới tên của chính mình. Vì thế David Hilbert thông báo các buổi giảng của bà dưới tên ông. Trong danh mục mùa đông 1916 đến 1917 có dòng: "Xê-mi-na Vật lý toán: Giáo sư Hilbert, với sự giúp đỡ của Tiến sĩ E Noether, thứ hai từ 4 đến 6 giờ, không thu học phí." Mãi đến năm 1919 bà mới được phép giảng dạy chính thức. Năm 1924 B. L. van der Waerden đến học với bà một năm, và phần lớn tập hai cuốn *Moderne Algebra* của ông là công trình của bà. Ông viết rằng với bà, quan hệ giữa các số, các hàm và các phép toán chỉ trở nên trong sáng khi chúng không còn dính vào những vật cụ thể nào. Câu chuyện này cũng thử nhìn theo cách ấy: ấm nước, cái cân và con dốc là ba thứ khác nhau, nhưng đều giải thích được bằng một ánh xạ với hạt nhân và ảnh của nó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Emmy Amalie Noether", MacTutor History of Mathematics Archive.*
