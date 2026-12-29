---
title: Đàn thỏ của nhà toán học Fibonacci
---

::: sofar
**Chuyện đã qua.** Chiếc chong chóng đã đứng yên, và ba mươi con thuyền khách đã vào bến. Trưa chủ nhật là giờ xuất phát cuộc đua. Nhưng từ trên mái nhà, hai anh em thấy hàng rào của trang trại thỏ nằm dưới đất, còn cỏ thì lay động khắp nơi. Ông Edmund xưa nay chẳng chạy bao giờ, vậy mà ông đang chạy trên con đường dốc, tay giơ một quyển sổ lên cao quá đầu.
:::

"Chúng nó *ra hết* rồi!" ông Edmund kêu.

Ba mươi thủy thủ đoàn vừa buộc dây xong thì được mời lên đồi, nhớ mang theo đèn. Lần này chẳng ai ở xa quá để không nghe thấy giọng bà Sorrel. Họ đứng thành một vòng quanh trang trại, nắm tay nhau, rồi chầm chậm bước vào trong. Ở giữa vòng, bên mấy thùng bắp cải cuối cùng, ông Edmund gọi tên từng con thỏ, hết con này đến con khác. Đến nửa đêm mới xong.

![Hình 1. Đêm thứ sáu trên đồi. Ba mươi thủy thủ đoàn làm hàng rào, vì hàng rào đang nằm dưới đất.](figs/1-ring.svg)

Bà Nell vá hàng rào bằng vải buồm, khâu hai đường chỉ. Rồi bà giơ một cái cọc lên trước ánh đèn. "Không phải tại bão đâu," bà nói. "Đây là vết răng. Mà nó bị đẩy đổ từ bên trong."

"Chúng nó đói," ông Edmund nói.

Sáng thứ bảy họ đếm lại. Có một trăm bốn mươi tư đôi. Thiếu mất một chú thỏ con, cho đến khi có người nhìn ra sau nhà kho. Nó đang ngủ, dựa vào Euclid, còn Euclid thì nhìn thẳng về phía trước và mong là không ai để ý.

"Thế mà ông chỉ có bắp cải cho bảy mươi bảy đôi," ông Edmund nói. "Ông làm đúng hết cả rồi! Ông cân hai lần rồi!"

Trong nhà kho, ông đặt một tờ phiếu lên bàn. Đó là phiếu đặt bắp cải của hãng Edmund & Sons, do một người anh em họ của ông nghĩ ra. Mỗi tháng một lần, chiếc thuyền xanh chở bắp cải đến, và một tờ phiếu dùng được đến hết năm. Trên phiếu chỉ có hai ô.

*Chuyến đầu:* 3 *thùng. Mỗi chuyến sau gấp* 1,5 *lần chuyến trước.*

"Một thùng nuôi một đôi trong một tháng," ông Edmund nói. "Lúc ông điền phiếu, ông có ba đôi. Tháng trước đó ông có hai đôi. Ba chia hai là một rưỡi. Sai ở chỗ nào?"

Chẳng ai tìm ra chỗ sai. Nhưng chiếc thuyền xanh đang đậu ở bến, chờ tờ phiếu mới cho năm sau, và đúng trưa thì nó nhổ neo.

## Lớn và bé

Ngay trang đầu quyển sổ, ông Edmund đã ghi lại thỏ của ông sinh sôi thế nào. *Một đôi thỏ bé cần một tháng để lớn. Từ đó, mỗi tháng một đôi thỏ lớn sinh thêm một đôi thỏ bé. Thỏ của tôi không chết. Tôi là người nuôi thỏ giỏi.*

"Thế thì chỉ cần hai con số," Oliver nói. "Bao nhiêu đôi lớn, bao nhiêu đôi bé. Sang tháng sau, đôi nào đang có mặt ở đây cũng thành thỏ lớn. Còn số đôi bé thì bằng số đôi lớn hôm nay." Cậu viết số đôi lớn ở trên, số đôi bé ở dưới. Một năm trước, mọi chuyện bắt đầu từ một đôi thỏ bé.

$$F=\begin{pmatrix}1&1\\1&0\end{pmatrix}\qquad\begin{pmatrix}0\\1\end{pmatrix}\mapsto\begin{pmatrix}1\\0\end{pmatrix}\mapsto\begin{pmatrix}1\\1\end{pmatrix}\mapsto\begin{pmatrix}2\\1\end{pmatrix}\mapsto\begin{pmatrix}3\\2\end{pmatrix}\mapsto\begin{pmatrix}5\\3\end{pmatrix}$$

"Đây là một cỗ máy," Alice nói. "Mỗi tháng nó quay tay quay một vòng."

Cộng số đôi lớn với số đôi bé thì được đúng những con số trong sổ ông Edmund. Số nào cũng bằng tổng của hai số đứng trước nó.

$$1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ 21,\ 34,\ 55,\ 89,\ 144$$

"Vậy phải viết gì vào ô?" Oliver hỏi, và cậu chia mỗi số cho số đứng ngay trước.

$$1,\ \ 2,\ \ 1{,}5,\ \ 1{,}667,\ \ 1{,}6,\ \ 1{,}625,\ \ 1{,}615,\ \ 1{,}619,\ \ \ldots$$

"Nhưng mỗi tháng lại ra một số khác!" ông Edmund rên lên. "Giá ông điền phiếu sớm hơn một tháng thì ông đã viết số *hai* rồi."

"Thế thì bây giờ ông có một nghìn không trăm hai mươi tư thùng," Oliver nói, cậu đã tính xong ngay. "Ông cứ lấy số mới nhất ấy. Một trăm bốn mươi tư chia tám mươi chín."

"Lần trước ông cũng làm thế," ông Edmund nói. "Ông cũng lấy số mới nhất."

Câu ấy thì không ai trả lời được. Lúc đó đã mười giờ.

## Cây kim

Alice đã thôi không chia nữa. Cô đang vẽ đàn thỏ thành những mũi tên, đôi lớn tính về phía đông, đôi bé tính về phía bắc. Đàn thứ nhất chỉ thẳng lên trên. Đàn thứ hai nằm ngang. Đàn thứ ba lại chúc lên, nhưng ít hơn, đàn thứ tư lại ngả xuống, cũng ít hơn.

"Nó lắc," cô nói. "Như cây kim la bàn lúc mình vừa đặt xuống bàn."

"Thế rồi cây kim sẽ làm gì?" giáo sư hỏi.

"Nó dừng lại ạ."

"Dừng ở đâu?"

*Tìm cái gì không quay.* Alice bật dậy nhanh đến nỗi chú thỏ con thức giấc. "Trong ấy có một *con đường*! Đàn thỏ nào nằm trên con đường ấy thì lúc nào cũng có bằng ấy phần lớn, bằng ấy phần bé. Nó chỉ to ra thôi, và lần nào cũng to ra bằng cùng một con số. Con số ấy chính là số phải viết vào ô!"

![Hình 2. Đàn thỏ trong sáu tháng đầu. Đôi lớn tính về phía đông, đôi bé tính về phía bắc. Các mũi tên lúc nằm bên này, lúc nằm bên kia con đường chấm chấm, và mỗi lần một gần hơn.](figs/2-needle.svg)

Đoạn sau thì đến lúc này hai anh em nhắm mắt cũng làm được. Đường dốc cộng lại bằng 1, định thức bằng $-1$.

$$\lambda^2-\lambda-1=0\qquad\lambda=\frac{1\pm\sqrt5}{2}\qquad1{,}618\ldots\ \text{ và }\ -0{,}618\ldots$$

Trên con đường thứ nhất, cứ một đôi bé thì có 1,618 đôi lớn, và mỗi tháng đàn thỏ to gấp 1,618 lần. Trên con đường thứ hai...

"*Âm* sáu phần mười con thỏ ạ?" Oliver nói. "Thế nó ăn bằng đầu nào?"

Ông Edmund có vẻ muốn đặt mua sẵn cái gì đó cho nó, để phòng xa.

"Nhưng đàn thỏ này có bao giờ nằm trên con đường ấy đâu," Oliver nói tiếp. "Nó bắt đầu từ một đôi bé, chẳng có đôi lớn nào. Việc gì nó phải nghe theo con số của em?"

Câu hỏi hay, và Alice phải dùng hết cả một tờ giấy để trả lời. Với từng tháng, cô tính xem bên cạnh những đôi bé *đáng lẽ* phải có bao nhiêu đôi lớn, tức là gấp 1,618 lần. Rồi cô viết ra đàn thỏ thật lệch mất bao nhiêu.

$$-1{,}618,\ \ 1,\ \ -0{,}618,\ \ 0{,}382,\ \ -0{,}236,\ \ 0{,}146,\ \ -0{,}090$$

Cô nhìn hàng số ấy một lúc lâu. Rồi cô chia mỗi số cho số đứng trước, và lần nào cũng ra cùng một kết quả.

"Nó đây rồi," cô nói. "Con thỏ âm của anh đây này! Nó không phải là con vật, nó là *cái lắc*. Dấu âm quăng nó từ bên này sang bên kia, còn sáu phần mười thì làm nó nhỏ đi. Con số thứ nhất làm đàn thỏ lớn lên. Con số thứ hai chỉ là tiếng ồn lúc ban đầu, và nó tự tắt."

Cô quay sang ông Edmund. "Ông có làm sai gì đâu ạ. Ông chỉ làm sớm quá thôi. Lúc ông điền phiếu, đàn thỏ lệch mất bốn phần mười đôi, mà cả đàn mới có ba đôi. Hôm nay nó lệch chưa đến một phần trăm đôi, trong một trăm bốn mươi tư đôi. Hôm nay thì ông chia được rồi."

"Ông viết 1,6 không được à?" ông Edmund hỏi. "Cho nó ngắn."

"Ông thử xem," giáo sư nói.

Trong ô có chỗ cho ba chữ số sau dấu phẩy. Bạn tự điền phiếu đi, trước khi thuyền nhổ neo.

::: {.play #cabbage-form}
![](figs/play-still.svg)

**Tờ phiếu bắp cải.** Chuyến đầu thì đúng: 144 thùng cho 144 đôi. Bây giờ hãy chọn con số cho ô thứ hai, rồi nhìn mười hai tháng tiếp theo. Cột chúc xuống dưới vạch là thỏ đói, cột dựng lên trên vạch là bắp cải thối. Trên giấy: viết 144 và 89, rồi cứ cộng hai số cuối với nhau để có đàn thỏ từng tháng. Bên cạnh, nhân 144 với con số của bạn, rồi lại nhân, rồi lại nhân.
:::

## Bốn mươi sáu nghìn

Ông Edmund nắn nót viết 1,618 vào ô, rồi thổi cho khô mực.

"Thế này là đúng cho cả năm à?"

"Đúng cho năm nào cũng được ạ," Oliver nói. Cậu thích những con số lớn, và bây giờ cậu có đồ nghề để làm ra chúng. "Thậm chí chẳng cần đi từng tháng. Lấy mười hai số 1,618 nhân với nhau thì được 322, gần như không sai một sợi tóc. Vậy một năm nữa, ông sẽ có một trăm bốn mươi tư nhân ba trăm hai mươi hai." Cậu nhắm mắt lại. "Bốn mươi sáu nghìn, ba trăm sáu mươi tám đôi."

Nhà kho lặng đi. Nghe rõ cả tiếng nhai.

"Ở đâu?" ông Edmund hỏi.

Mọi người cùng nhìn ngọn đồi. Ngọn đồi không to.

"Mình làm ngược mất rồi," Alice nói. "Giống hôm qua ấy. Mình cứ đi tìm số bắp cải cho đúng với con số. Nhưng phải làm cho *con số* nhỏ đi mới được."

"Ông không ăn thịt chúng nó đâu," ông Edmund nói ngay. "Con nào cũng có tên."

"Ông cho bớt đi cũng được mà. Mỗi tháng đàn thỏ to gấp 1,618 lần. Phải nhân với bao nhiêu để nó trở về một?"

Oliver lấy một chia cho 1,618. Cậu nhìn kết quả, rồi nhìn sang tờ giấy có hai nghiệm. "0,618. Lại là con thỏ âm! Chỉ mất mỗi dấu âm."

"Vậy cứ một trăm đôi thì giữ sáu mươi hai," Alice nói, "và cho đi ba mươi tám."

"Nhưng cho *ai*?" ông Edmund kêu.

Không ai nói gì. Rồi lần lượt, từng người quay ra cửa sổ. Dưới kia là bến cảng, trong bến cảng là ba mươi con thuyền từ chín bến cảng khác, và trên bảy con thuyền có trẻ con.

Mỗi thuyền nhận hai đôi, bảy thuyền có trẻ con được thêm đôi thứ ba. Tất cả là sáu mươi bảy đôi, còn bảy mươi bảy đôi ở lại trên đồi. "Bảy mươi bảy đôi thì ông có đủ bắp cải," ông Edmund nói. Ông đếm lại một lần nữa, rồi phải lấy khăn tay ra.

Mười hai giờ kém năm, ông gạch những gì đã viết. Ô thứ nhất ông viết 77, ô thứ hai ông viết 1.

"Thế còn chín bến cảng kia thì sao ạ?" Oliver hỏi, khi chiếc thuyền xanh đã đi. "Rồi cũng có ngày họ có bốn mươi sáu nghìn đôi."

"Ông nghĩ đến chuyện ấy rồi," ông Edmund nói. Trên bàn là chín lá thư gửi cho chín người anh em họ. "Họ bán hàng rào."

Giáo sư viết câu của ông vào mặt sau tờ phiếu cũ:

> *Lúc đầu, con số nào của cỗ máy cũng được nói. Một thời gian sau, cháu chỉ còn nghe thấy con số lớn nhất.*

## Bí mật toán học

Quy tắc làm ra số tiếp theo từ hai số cuối cùng gọi là **hệ thức truy hồi tuyến tính**. Nó trông như một sợi dây xích, nhưng nếu đặt hai số đứng cạnh nhau vào một mũi tên thì nó là một cỗ máy, và mỗi bước là một vòng tay quay. Vậy nên mọi điều học được hôm thứ năm đều dùng được. Tách mũi tên đầu tiên thành hai phần nằm trên hai con đường. Mỗi phần lớn lên theo con số riêng của nó, ngoài ra không có gì khác. Cộng hai phần lại, ta có đàn thỏ của tháng $n$ mà không cần đến những tháng trước:

$$F_n=\frac{\varphi^n-\psi^n}{\sqrt5}\qquad\varphi=\frac{1+\sqrt5}{2}\approx1{,}618\qquad\psi=\frac{1-\sqrt5}{2}\approx-0{,}618$$

Các số $F_n$ là **số Fibonacci**, còn $\varphi$ gọi là **tỷ lệ vàng**. Đàn thỏ nào cũng là số nguyên, vậy mà công thức lại cần đến căn bậc hai của năm. Lần nào các căn ấy cũng triệt tiêu lẫn nhau. Và vì phần có $\psi$ luôn nhỏ hơn một nửa, ta có thể bỏ nó đi rồi làm tròn: đàn thỏ tháng thứ 12 là $\varphi^{12}/\sqrt5\approx144{,}001$.

![Hình 3. Đàn thỏ mỗi tháng chia cho đàn thỏ tháng trước, từ tháng 2 đến tháng 12. Vòng đỏ là tháng ông Edmund điền phiếu.](figs/3-quotients.svg)

Tỷ lệ vàng có mặt ở đây không phải vì lũ thỏ biết hình học. Nó có mặt vì nó là trị riêng lớn nhất của cỗ máy thỏ. Trang trại khác thì có những con số khác. Với mọi quy tắc kiểu này, cách tìm đều như nhau:

$$a_{k+2}=p\,a_{k+1}+q\,a_k\qquad\lambda^2=p\lambda+q\qquad a_k=c_1\lambda_1^k+c_2\lambda_2^k$$

Hai số $c_1$ và $c_2$ đến từ lúc bắt đầu, còn $\lambda_1$ và $\lambda_2$ đến từ quy tắc. Công thức này đúng khi $\lambda_1$ và $\lambda_2$ khác nhau. Nếu chúng bằng nhau thì cỗ máy giống cái tời thứ hai hôm thứ năm: nó chỉ có một con đường, và công thức cần thêm một phần nữa, là $k\lambda^k$.

Còn nếu không biết quy tắc thì sao? Hãy nhìn lại hình 3. Một người chưa từng thấy con thỏ nào, trong tay chỉ có mười hai con số của quyển sổ, vẫn đọc được số 1,618 ở cuối hình. Cứ để cỗ máy chạy, nó sẽ tự nói ra con số lớn nhất của mình.

## Câu đố

1. Một người anh em họ của ông Edmund bắt đầu với một đôi lớn và ba đôi bé. Viết ra số đôi thỏ của ông ấy trong sáu tháng. Về lâu dài, phải viết số nào vào phiếu của ông ấy?
2. Ở bến cảng đầm lầy, mỗi tháng một đôi lớn sinh *hai* đôi bé. Bắt đầu với một đôi bé. Tìm cỗ máy và hai con số của nó. Mỗi tháng phải giữ lại bao nhiêu phần của đàn thỏ để đàn luôn đông như cũ?
3. Từ nhà kho xuống đường có mười bậc thang. Mỗi lần Oliver bước một bậc hoặc hai bậc. Cậu có bao nhiêu cách đi xuống? Hãy bắt đầu với cái thang một bậc, rồi hai bậc.
4. Ở một trang trại kỳ lạ, mỗi số bằng bốn lần số cuối cùng trừ đi bốn lần số đứng trước nó. Dãy số bắt đầu bằng 0 và 1. Tìm bốn số tiếp theo, và một công thức cho tất cả.

::: answers
**1.** 4, 5, 9, 14, 23, 37. Thương cuối cùng khoảng 1,61, và về lâu dài phiếu cần số 1,618. Lúc bắt đầu thì khác, nhưng cỗ máy vẫn là cỗ máy ấy. **2.** Cỗ máy là $\begin{pmatrix}1&1\\2&0\end{pmatrix}$ với $\lambda^2-\lambda-2=0$, nên hai con số là 2 và $-1$. Đàn thỏ là 1, 1, 3, 5, 11, 21. Về lâu dài nó tăng gấp đôi, nên phải giữ lại một nửa. Ở đây cái lắc không bao giờ nhỏ đi, nhưng bên cạnh một đàn thỏ cứ gấp đôi mãi thì chẳng ai nghe thấy nó. **3.** Bước cuối cùng của cậu là một bậc hoặc hai bậc. Vậy số cách đi mười bậc bằng số cách đi chín bậc cộng số cách đi tám bậc: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89. Có 89 cách. **4.** 4, 12, 32, 80. Phương trình $\lambda^2=4\lambda-4$ có nghiệm 2 hai lần, và công thức là $k\cdot2^k/2$.
:::

## Chỗ câu chuyện nói chưa thật

Thỏ thật không ngăn nắp như thế. Một con thỏ cái đẻ mỗi lứa từ ba đến bảy con, thỏ con phải ba bốn tháng mới lớn chứ không phải một tháng, và thỏ có chết, dù ở trang trại tốt nhất. Quy tắc trong sổ ông Edmund đã tám trăm tuổi, và người ta đặt ra nó để dạy làm tính cộng. Một quy tắc cẩn thận hơn sẽ có nhiều con số hơn, mỗi lứa tuổi một số, nhưng đoạn kết thì vẫn vậy: một thời gian sau, chỉ còn nghe thấy con số lớn nhất. Và xin đừng mang thỏ đến nơi chưa có thỏ. Năm 1859 ở Úc, một người thả vài con để đi săn. Mười năm sau, mỗi năm người ta bắn hai triệu con, mà thỏ vẫn chẳng ít đi.

## Trên bến tàu

Buổi tối, hai anh em ngồi ở cuối bến tàu. Trên ba mươi boong thuyền, người ta đang cho thỏ ăn, và ngoài vịnh, những cái phao của cuộc đua đã nằm sẵn trên mặt nước. Oliver vừa viết xong một bài thơ, và Alice đọc to lên. Cô đếm đếm trên đầu ngón tay, rồi đếm lại lần nữa.

::: verse
| Một
| đôi,
| hai đôi,
| rồi ba đôi.
| Năm đôi thì ngủ thôi.
| Tám đôi ăn bắp cải, ăn xong rồi.
| Mười ba đôi gặm đổ cả hàng rào, rủ nhau xuống đồi chơi.
:::

"Nó lớn lên này," cô nói. "Một, một, hai, ba, năm, tám, mười ba. Anh đếm từng *tiếng* một!"

"Dòng sau có hai mươi mốt tiếng," Oliver nói. "Dòng sau nữa thì quyển sổ không đủ rộng."

Cô lấy quyển sổ của mình ra. Cô vẫn chưa nhìn xuống nước. Cô viết: *bốn ô một phần mười sáu về phía đông, một ô mười lăm phần mười sáu về phía bắc.* Rồi cô đứng dậy, trải tấm hải đồ lên lan can, và tìm chiếc thuyền đỏ.

Nó nằm đúng chỗ ấy.

Oliver im lặng một lúc. "Em viết ra *trước*," cậu nói.

"Nó giống cái lắc của đàn thỏ. Chiều nào nó cũng đi một quãng bằng nửa chiều hôm trước." Cô lật ngược từng trang, về đến thứ hai. "Vậy phải có một cỗ máy làm chuyện ấy. Cỗ máy nhả ra cái gì thì em có hết, anh Oliver ạ. Em có đủ sáu ngày. Nhưng em chẳng biết nó là cái gì, cũng chẳng biết nó ở đâu."

Dưới gầm bến tàu, thủy triều đã đổi chiều. Không một tiếng động, nước rút khỏi bến cảng, chảy qua phiến đá cũ.

## Hai tấm thẻ trong ngăn kéo của giáo sư

*Điều gì viết trên thẻ đều có thật. Còn lại là truyện.*

::: card
**Người ấy là ai? · Người có bức tường**

Leonardo người thành Pisa sinh khoảng năm 1170. Cha ông làm việc cho các nhà buôn Pisa ở Bugia, nay là Béjaïa thuộc Algeria, và ở đó cậu bé học tính bằng chữ số Ấn Độ. Năm 1202 ông viết một quyển sách dày về những chữ số ấy, quyển *Liber abaci*. Một bài toán trong sách mở đầu thế này: "Một người đặt một đôi thỏ vào một nơi bốn bề có tường bao quanh." Tường, chứ không phải hàng rào! Đôi khi ông tự gọi mình là Bigollo, có thể nghĩa là kẻ lang thang, cũng có thể là kẻ vô tích sự. Năm 1240 thành phố trả lương cho ông, và tờ sắc lệnh gọi ông là "bậc thầy nghiêm trang và uyên bác Leonardo Bigollo". Ngày nay người ta biết ông nhiều hơn qua biệt danh Fibonacci. Công thức có căn bậc hai của năm mang tên Jacques Binet, người tìm ra nó năm 1843. Abraham de Moivre thì đã tìm ra từ năm 1718.

*Nguồn: MacTutor, "Leonardo Pisano Fibonacci" và "Jacques Philippe Marie Binet".*
:::

::: card
**Chuyện xảy ra thế nào? · Các nhà thơ đến trước**

Trong thơ cổ Ấn Độ, một âm tiết ngắn chiếm một nhịp, một âm tiết dài chiếm hai nhịp. Có thể làm được bao nhiêu dòng thơ dài đúng sáu nhịp? Âm tiết cuối cùng hoặc ngắn hoặc dài. Vậy chỉ cần cộng số dòng có năm nhịp với số dòng có bốn nhịp. Học giả Hemachandra, sống ở Gujarat, nêu quy tắc này vào khoảng năm 1150, khi ông viết về thơ chứ không phải về toán. Gopala đã có những con số ấy trước năm 1135, và Virahanka còn có trước đó vài trăm năm. Chúng là 1, 2, 3, 5, 8, 13. Vậy những con số này thuộc về các nhà thơ trước, còn lũ thỏ đến sau Hemachandra khoảng năm mươi năm.

*Nguồn: Florian Luca và Vandita Patel, "On perfect powers that are sums of two Fibonacci numbers", 2017; Subhash Kak, "The Golden Mean and the Physics of Aesthetics", 2004.*
:::

::: links
**Truyện sau:** 8.8, *Mũi tên chiến thắng sau một nghìn lần*. Alice có sáu ngày trong quyển sổ, mà không có bản vẽ của cỗ máy.

**Quay lại:** 8.4, *Cỗ máy trở nên đơn giản*, nơi mỗi con đường có con số riêng của nó, và 8.6, *Mũi tên bước vào thế giới số ảo*, nơi một con số được làm nhỏ đi vừa kịp lúc.

**Bưu thiếp từ ga S18** (Phòng ủ bánh): *"Anh Edmund thân mến, bột của chúng tôi chỉ có một con số, và nó nở gấp đôi trong lúc chúng tôi ngủ. Của anh có hai. Hãy mừng là số thứ hai nhỏ. Edmund & Sons, chi nhánh Bột Chua."*

**Bưu thiếp từ ga D1** (Thành phố của những cây cầu): *"Oliver thân mến, chúng tôi đếm số cách leo một cái thang và số cách lát một lối đi, và cứ hai cánh cửa thì sau một cánh lại thấy thỏ. Thỏ của cháu à? Edmund & Sons, chi nhánh Lát Đường."*

**Trong Math3 Handbook:** A1, mục 8.7, mệnh đề `prop:eig-recurrence`, ví dụ `ex:eig-fibonacci` và hệ quả `cor:eig-two-term`.
:::
